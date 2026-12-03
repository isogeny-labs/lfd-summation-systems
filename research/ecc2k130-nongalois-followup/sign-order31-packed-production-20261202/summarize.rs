//! Summarize an already executed packed count census. No graph construction.
//! This diagnostic preserves zero/censored rows and does not admit a new run.
use std::collections::{BTreeMap, BTreeSet};
const CAP: u64 = 20_000_000;
const STATE_CAP: u64 = 200_000;
const EDGE_CAP: u64 = 2_000_000;
const HEADER: &str = "k,zero_mask,subset,support,states,raw_edges,raw_baseline_status,valuation_status,valuation_work_units,filtered_edges,cyclic_vertices,cyclic_edges,core_states,w1,w2,arm_edges,projected_edges,nonzero_words,baseline_work_units,extra_work_units,work_units,work_headroom,forward_offset_capacity,forward_edge_capacity,coefficient_capacity,reverse_offset_capacity,reverse_edge_capacity,ids_capacity,packed_capacity,deficit_capacity,packed_payload_bytes,added_payload_bytes,dfs_stack_peak_capacity,reverse_stack_peak_capacity,sizes_capacity,finish_capacity,status,stop_stage";
struct Row {
    fields: Vec<String>,
}
fn quoted(s: &str) -> String {
    let mut out = String::from("\"");
    for c in s.chars() {
        match c {
            '\\' => out.push_str("\\\\"),
            '"' => out.push_str("\\\""),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if c < ' ' => out.push_str(&format!("\\u{:04x}", c as u32)),
            _ => out.push(c),
        }
    }
    out.push('"');
    out
}
impl Row {
    fn number(&self, i: usize) -> Option<u64> {
        if self.fields[i] == "NA" {
            None
        } else {
            Some(self.fields[i].parse().expect("numeric CSV cell"))
        }
    }
    fn required(&self, i: usize) -> u64 {
        self.number(i).expect("required numeric CSV cell")
    }
    fn key(&self) -> (u64, u64, u64) {
        (self.required(0), self.required(1), self.required(2))
    }
    fn status(&self) -> &str {
        &self.fields[36]
    }
    fn json(&self, headers: &[&str]) -> String {
        let fields: Vec<_> = headers
            .iter()
            .enumerate()
            .map(|(i, name)| {
                let value = if [6, 7, 36, 37].contains(&i) {
                    quoted(&self.fields[i])
                } else {
                    self.number(i)
                        .map_or_else(|| "null".to_owned(), |v| v.to_string())
                };
                format!("{}:{value}", quoted(name))
            })
            .collect();
        format!("{{{}}}", fields.join(","))
    }
    fn validate(&self) {
        let (k, z, j) = self.key();
        assert!([2, 3].contains(&k) && z < 16 && j < 8, "invalid key");
        let work = self.required(20);
        assert!(work <= CAP, "charged budget exceeded");
        assert_eq!(
            u128::from(work) + u128::from(self.required(21)),
            u128::from(CAP),
            "headroom mismatch"
        );
        if let (Some(base), Some(extra)) = (self.number(18), self.number(19)) {
            assert_eq!(
                u128::from(base) + u128::from(extra),
                u128::from(work),
                "counter split mismatch"
            );
        }
        match self.status() {
            "zero" => {
                assert_eq!(self.fields[6], "zero");
                assert_eq!(self.fields[7], "zero");
                assert_eq!(self.fields[37], "none");
                for i in 3..36 {
                    if [6, 7, 21].contains(&i) {
                        continue;
                    }
                    assert_eq!(
                        self.number(i),
                        Some(0),
                        "zero case has nonzero/unknown field {i}"
                    );
                }
            }
            "ok" => {
                assert_eq!(self.fields[7], "ok");
                assert_eq!(self.fields[37], "none");
                let n = self.required(4);
                let e = self.required(9);
                let a = self.required(10);
                let ec = self.required(11);
                let p = self.required(15);
                let q = self.required(16);
                let h = self.required(17);
                assert!(n <= STATE_CAP && e <= EDGE_CAP);
                assert!(a <= n && ec <= e && h <= a);
                assert!(u128::from(p) + u128::from(q) <= u128::from(ec));
                assert!(self.required(12) <= n && self.required(12) <= 65535);
                let terms = if k == 2 { 1u128 } else { 3u128 };
                let expected = 4 * u128::from(n)
                    + 1
                    + u128::from(p)
                    + 3 * u128::from(q)
                    + terms * u128::from(h);
                assert_eq!(
                    u128::from(self.required(19)),
                    expected,
                    "extra meter identity"
                );
                assert_eq!(
                    self.required(18),
                    self.required(8),
                    "predecessor baseline changed"
                );
                for i in [22, 25] {
                    assert!(
                        self.required(i) > n && self.required(i) <= STATE_CAP + 1,
                        "offset capacity guard"
                    );
                }
                for i in [23, 24, 26] {
                    assert!(
                        self.required(i) >= e && self.required(i) <= EDGE_CAP,
                        "edge array capacity guard"
                    );
                }
                for i in [28, 29] {
                    assert!(
                        self.required(i) >= n && self.required(i) <= STATE_CAP,
                        "new vertex array capacity guard"
                    );
                }
                assert!(self.required(27) >= n, "SCC IDs capacity");
                assert_eq!(
                    u128::from(self.required(30)),
                    8 * u128::from(self.required(28)),
                    "packed payload"
                );
                assert_eq!(
                    u128::from(self.required(31)),
                    u128::from(self.required(30)) + u128::from(self.required(29)),
                    "added payload"
                );
                for i in [13, 14, 32, 33, 34, 35] {
                    self.required(i);
                }
            }
            "work_cap" | "edge_cap" | "state_cap" | "overflow" | "allocation" | "invalid" => {
                assert_ne!(self.fields[37], "none");
                for i in 10..18 {
                    assert_eq!(self.number(i), None, "censored count must remain unknown");
                }
            }
            _ => panic!("unknown row status"),
        }
    }
}
fn main() {
    let args: Vec<_> = std::env::args().collect();
    assert_eq!(args.len(), 2, "Usage: summarize <production-census.csv>");
    let text = std::fs::read_to_string(&args[1]).expect("read executed census");
    let mut lines = text.lines();
    assert_eq!(lines.next(), Some(HEADER), "unexpected census schema");
    let headers: Vec<_> = HEADER.split(',').collect();
    let mut keys = BTreeSet::new();
    let mut statuses = BTreeMap::<String, usize>::new();
    let mut rows = Vec::new();
    for line in lines {
        assert!(!line.is_empty(), "blank census row");
        let row = Row {
            fields: line.split(',').map(str::to_owned).collect(),
        };
        assert_eq!(row.fields.len(), headers.len(), "wrong field count");
        assert!(keys.insert(row.key()), "duplicate key");
        row.validate();
        *statuses.entry(row.status().to_owned()).or_default() += 1;
        rows.push(row);
    }
    assert_eq!(keys.len(), 256);
    for k in [2, 3] {
        for z in 0..16 {
            for j in 0..8 {
                assert!(keys.contains(&(k, z, j)));
            }
        }
    }
    let successful: Vec<_> = rows.iter().filter(|r| r.status() == "ok").collect();
    let censored: Vec<_> = rows
        .iter()
        .filter(|r| !["ok", "zero"].contains(&r.status()))
        .collect();
    let total_w1: u128 = successful.iter().map(|r| u128::from(r.required(13))).sum();
    let total_w2: u128 = successful.iter().map(|r| u128::from(r.required(14))).sum();
    let max_work = rows.iter().max_by_key(|r| r.required(20)).unwrap();
    let max_extra = successful.iter().max_by_key(|r| r.required(19));
    let max_w1 = successful.iter().max_by_key(|r| r.required(13));
    let max_w2 = successful.iter().max_by_key(|r| r.required(14));
    let late_refusals: Vec<_> = successful.iter().filter_map(|r| {
        let candidates = u128::from(r.required(13)) + u128::from(r.required(14));
        let lower = u128::from(r.required(20)) + candidates;
        if lower <= u128::from(CAP) { return None; }
        Some(format!("{{\"k\":{},\"zero_mask\":{},\"subset\":{},\"work_units\":{},\"w1\":{},\"w2\":{},\"candidate_products\":{candidates},\"optimistic_cumulative_visits\":{lower},\"excess_over_cap\":{}}}",
            r.required(0), r.required(1), r.required(2), r.required(20), r.required(13), r.required(14), lower - u128::from(CAP)))
    }).collect();
    let status_json: Vec<_> = statuses
        .iter()
        .map(|(s, n)| format!("{}:{n}", quoted(s)))
        .collect();
    let row_json = |r: Option<&&Row>| r.map_or_else(|| "null".to_owned(), |r| r.json(&headers));
    println!("{{");
    println!("  \"schema\":\"packed-count-summary-v1\",");
    println!("  \"row_count\":{},", rows.len());
    println!("  \"unique_key_count\":{},", keys.len());
    println!("  \"statuses\":{{{}}},", status_json.join(","));
    println!("  \"graph_visit_cap\":{CAP},");
    println!("  \"validated\":[\"all256keys\",\"extra_meter_identity\",\"baseline_counter_equality\",\"cumulative_budget_and_headroom\",\"edge_array_and_new_array_capacities\",\"payload_identity\",\"zero_and_censored_semantics\"],");
    println!("  \"candidate_totals_over_successful_rows\":{{\"w1\":{total_w1},\"w2\":{total_w2},\"combined\":{}}},", total_w1 + total_w2);
    println!("  \"max_work_row\":{},", max_work.json(&headers));
    println!("  \"max_extra_row\":{},", row_json(max_extra));
    println!("  \"max_w1_row\":{},", row_json(max_w1));
    println!("  \"max_w2_row\":{},", row_json(max_w2));
    let largest_input = rows.iter().find(|r| r.key() == (3, 0, 7)).unwrap();
    println!(
        "  \"largest_archived_input_row\":{},",
        largest_input.json(&headers)
    );
    println!(
        "  \"censored_rows\":[{}],",
        censored
            .iter()
            .map(|r| r.json(&headers))
            .collect::<Vec<_>>()
            .join(",")
    );
    println!("  \"literal_continuation_lower_bound\":{{");
    println!("    \"meaning\":\"After the executed count pipeline, charge one additional visit per W1 or W2 candidate; excludes further setup, arithmetic, accumulation, allocation and determinant work. This is an optimistic lower bound for that literal continuation only, not a lower bound for alternative algorithms or a new executed treatment.\",");
    println!("    \"rows_exceeding_cap\":{},", late_refusals.len());
    println!("    \"rows\":[{}]", late_refusals.join(","));
    println!("  }}");
    println!("}}");
}

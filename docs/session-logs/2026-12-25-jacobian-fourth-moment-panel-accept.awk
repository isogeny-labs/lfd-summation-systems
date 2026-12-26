# Validate the frozen Rust panel transcript, not a scientific enumerator.
BEGIN {
  n=split("570 514 586 706 594 570 450 450 474 618 530 658 546 506 522 666 522 450 602 418 514 610 562 402 498 554 546 434", expected, " ")
  FS=","
}
{
  line=$0
  sub(/^test panel \.\.\. /,"",line)
  $0=line
}
/^row,/ {
  if(NF!=8 || $2 !~ /^[0-9]+$/ || $2!=++rows || $2>317 || $7 !~ /^[0-9]+$/ || $7%8!=2) bad=1
  m=$7+0
  c=(164814244>2*m*137549 ? "norm1" : (164814244>2*m*103749 ? "inherited_norm" : "retained"))
  if($8!=c) bad=1
  if($2<=n && m!=expected[$2]) bad=1
  count[c]++; observed[m]++
}
/^hist,/ {
  if(NF!=3 || $2 !~ /^[0-9]+$/ || $3 !~ /^[0-9]+$/ || $3<1 || $2 in reported) bad=1
  reported[$2]=$3+0
}
/^terminal,fourth_moment_panel,/ {
  terminals++
  if(NF!=8 || $3!="normalized=317" || $4!="lifts=41210" || $8!="censors=0") bad=1
  split($5,a,"="); split($6,b,"="); split($7,d,"=")
  if(a[1]!="norm1" || b[1]!="inherited_extra" || d[1]!="retained" || a[2]!~/^[0-9]+$/ || b[2]!~/^[0-9]+$/ || d[2]!~/^[0-9]+$/) bad=1
  tn=a[2]+0; te=b[2]+0; tr=d[2]+0
}
END {
  for(m in observed) if(!(m in reported) || reported[m]!=observed[m]) bad=1
  for(m in reported) if(!(m in observed)) bad=1
  if(rows!=317 || terminals!=1 || tn!=count["norm1"] || te!=count["inherited_norm"] || tr!=count["retained"] || tn+te+tr!=317) bad=1
  if(bad) { print "panel acceptance failed" > "/dev/stderr"; exit 1 }
  print "panel acceptance passed: 317 rows, 28 written predictions, exact histogram and terminal reconciliation"
}

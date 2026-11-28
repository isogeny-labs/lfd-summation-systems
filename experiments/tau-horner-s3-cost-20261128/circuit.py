"""Matched bit-level S3 CNFs for the plain and tau-Horner m=2 arms."""


class Circuit:
    def __init__(self, n, modulus):
        self.n = n
        self.modulus = modulus
        self.nvars = 0
        self.clauses = []
        self.cache = {}
        self.zero = self.var()
        self.one = self.var()
        self.clause([-self.zero])
        self.clause([self.one])

    def var(self):
        self.nvars += 1
        return self.nvars

    def clause(self, literals):
        self.clauses.append(list(literals))

    def and_(self, a, b):
        if a == self.zero or b == self.zero or a == -self.one or b == -self.one:
            return self.zero
        if a == self.one:
            return b
        if b == self.one:
            return a
        if a == b:
            return a
        if a == -b:
            return self.zero
        key = ("and", min(a, b), max(a, b))
        if key not in self.cache:
            z = self.var()
            self.clause([-z, a])
            self.clause([-z, b])
            self.clause([z, -a, -b])
            self.cache[key] = z
        return self.cache[key]

    def or_(self, a, b):
        return -self.and_(-a, -b)

    def xor(self, a, b):
        if a == self.zero or a == -self.one:
            return b
        if b == self.zero or b == -self.one:
            return a
        if a == self.one or a == -self.zero:
            return -b
        if b == self.one or b == -self.zero:
            return -a
        if a == b:
            return self.zero
        if a == -b:
            return self.one
        key = ("xor", min(a, b), max(a, b))
        if key not in self.cache:
            z = self.var()
            self.clause([-a, -b, -z])
            self.clause([a, b, -z])
            self.clause([a, -b, z])
            self.clause([-a, b, z])
            self.cache[key] = z
        return self.cache[key]

    def xor_many(self, terms):
        value = self.zero
        for term in terms:
            value = self.xor(value, term)
        return value

    def reduce_monomial(self, degree):
        value = 1 << degree
        while value.bit_length() > self.n:
            value ^= self.modulus << (value.bit_length() - self.n - 1)
        return value

    def field_add(self, a, b):
        return [self.xor(x, y) for x, y in zip(a, b)]

    def field_square(self, a):
        outputs = [[] for _ in range(self.n)]
        for i, bit in enumerate(a):
            image = self.reduce_monomial(2 * i)
            for k in range(self.n):
                if image >> k & 1:
                    outputs[k].append(bit)
        return [self.xor_many(terms) for terms in outputs]

    def field_mul(self, a, b):
        outputs = [[] for _ in range(self.n)]
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                term = self.and_(x, y)
                image = self.reduce_monomial(i + j)
                for k in range(self.n):
                    if image >> k & 1:
                        outputs[k].append(term)
        return [self.xor_many(terms) for terms in outputs]

    def constant(self, value):
        return [self.one if value >> i & 1 else self.zero
                for i in range(self.n)]

    def s3(self, a, b, c):
        ab = self.field_mul(a, b)
        ac = self.field_mul(a, c)
        bc = self.field_mul(b, c)
        e = self.field_add(self.field_add(ab, ac), bc)
        return self.field_add(
            self.field_add(self.field_square(e), self.field_mul(ab, c)),
            self.constant(1),
        )

    def leq(self, a, b):
        less = self.zero
        equal = self.one
        for x, y in reversed(list(zip(a, b))):
            less = self.or_(less, self.and_(equal, self.and_(-x, y)))
            equal = self.and_(equal, -self.xor(x, y))
        self.clause([self.or_(less, equal)])

    def force_base_x(self, bits, allowed):
        for value in range(1 << len(bits)):
            if value in allowed:
                continue
            self.clause([(-bit if value >> i & 1 else bit)
                         for i, bit in enumerate(bits)])

    def build(self, ell, allowed_x, target_x, arm):
        assert arm in ("ordinary", "horner")
        x1 = [self.var() for _ in range(ell)]
        x2 = [self.var() for _ in range(ell)]
        self.force_base_x(x1, allowed_x)
        self.force_base_x(x2, allowed_x)
        a = x1 + [self.zero] * (self.n - ell)
        b = x2 + [self.zero] * (self.n - ell)
        if arm == "horner":
            a = self.field_square(a)
        else:
            self.leq(x1, x2)
        for bit in self.s3(a, b, self.constant(target_x)):
            self.clause([-bit])
        return x1 + x2

    def dimacs(self):
        lines = [f"p cnf {self.nvars} {len(self.clauses)}"]
        lines.extend(" ".join(map(str, clause)) + " 0"
                     for clause in self.clauses)
        return "\n".join(lines) + "\n"

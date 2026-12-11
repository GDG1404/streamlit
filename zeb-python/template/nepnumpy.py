# Een kleine versie van NumPy en PIL.Image in gewoon Python, zodat oefeningen
# met matrices en beeldverwerking ook in de browser (Brython) werken.
# Ze kan wat de labo's en het examenskelet gebruiken: np.zeros, np.ones,
# np.full, np.array, indexen [r, c] en [r][c], slices (ook met stap),
# .shape, .T, .copy(), rekenen met getallen en arrays, np.uint8 en
# Image.fromarray / Image.merge / .show().
# build.py controleert met de echte NumPy dat de resultaten gelijk zijn.


class _DType:
    def __init__(self, naam, conv):
        self.naam = naam
        self.conv = conv

    def __call__(self, x):
        if isinstance(x, ndarray):
            return x.astype(self)
        return self.conv(x)

    def __repr__(self):
        return "dtype('" + self.naam + "')"


def _naar_uint8(x):
    return int(x) % 256


float64 = _DType("float64", float)
int64 = _DType("int64", int)
uint8 = _DType("uint8", _naar_uint8)


def _dtype_van(d):
    if d is None or d is float or d is float64:
        return float64
    if d is int or d is int64:
        return int64
    if d is uint8:
        return uint8
    if isinstance(d, str):
        return {"float": float64, "float64": float64, "int": int64, "int64": int64, "uint8": uint8}[d]
    return float64


def _vorm_van(x):
    vorm = []
    while isinstance(x, (list, tuple)):
        vorm.append(len(x))
        if not x:
            break
        x = x[0]
    return tuple(vorm)


def _plat(x, uit):
    if isinstance(x, (list, tuple)):
        for e in x:
            _plat(e, uit)
    else:
        uit.append(x)


class ndarray:
    def __init__(self, vorm, data, dtype):
        self.shape = tuple(vorm)
        self._data = data
        self.dtype = dtype

    # ---- vorm ----
    @property
    def ndim(self):
        return len(self.shape)

    @property
    def size(self):
        n = 1
        for s in self.shape:
            n *= s
        return n

    def __len__(self):
        if not self.shape:
            raise TypeError("len() of unsized object")
        return self.shape[0]

    def _stappen(self):
        st = []
        n = 1
        for s in reversed(self.shape):
            st.insert(0, n)
            n *= s
        return st

    # ---- indexen ----
    def _norm_index(self, sleutel):
        if not isinstance(sleutel, tuple):
            sleutel = (sleutel,)
        if len(sleutel) > len(self.shape):
            raise IndexError("too many indices for array: array is " + str(len(self.shape))
                             + "-dimensional, but " + str(len(sleutel)) + " were indexed")
        sleutel = sleutel + (slice(None),) * (len(self.shape) - len(sleutel))
        per_as = []
        nieuwe_vorm = []
        for k, n in zip(sleutel, self.shape):
            if isinstance(k, slice):
                idx = list(range(*k.indices(n)))
                per_as.append(idx)
                nieuwe_vorm.append(len(idx))
            else:
                try:
                    i = int(k)
                except (TypeError, ValueError):
                    raise IndexError("only integers, slices (`:`) are valid indices")
                if i < -n or i >= n:
                    raise IndexError("index " + str(i) + " is out of bounds for axis with size " + str(n))
                per_as.append([i % n])
        return per_as, nieuwe_vorm

    def _posities(self, per_as):
        st = self._stappen()
        pos = [0]
        for idx, s in zip(per_as, st):
            pos = [p + i * s for p in pos for i in idx]
        return pos

    def __getitem__(self, sleutel):
        per_as, vorm = self._norm_index(sleutel)
        pos = self._posities(per_as)
        if not vorm:
            return self._data[pos[0]]
        return _Aanzicht(self, pos, vorm)

    def __setitem__(self, sleutel, waarde):
        per_as, vorm = self._norm_index(sleutel)
        pos = self._posities(per_as)
        self._schrijf(pos, vorm, waarde)

    def _schrijf(self, pos, vorm, waarde):
        conv = self.dtype.conv
        if isinstance(waarde, ndarray):
            if waarde.size == 1 and len(pos) != 1:
                w = conv(waarde._lijst_plat()[0])
                for p in pos:
                    self._data[p] = w
                return
            bron = waarde._lijst_plat()
            if waarde.shape != tuple(vorm) and len(bron) != len(pos):
                raise ValueError("could not broadcast input array from shape " + str(waarde.shape)
                                 + " into shape " + str(tuple(vorm)))
            if len(bron) != len(pos):
                raise ValueError("could not broadcast input array from shape " + str(waarde.shape)
                                 + " into shape " + str(tuple(vorm)))
            for p, w in zip(pos, bron):
                self._data[p] = conv(w)
        elif isinstance(waarde, (list, tuple)):
            self._schrijf(pos, vorm, array(waarde))
        else:
            w = conv(waarde)
            for p in pos:
                self._data[p] = w

    def _lijst_plat(self):
        return list(self._data)

    def __iter__(self):
        for i in range(len(self)):
            yield self[i]

    # ---- omzetten ----
    def tolist(self):
        def bouw(d, vorm):
            if not vorm:
                return d[0]
            if len(vorm) == 1:
                return list(d)
            stap = len(d) // vorm[0] if vorm[0] else 0
            return [bouw(d[i * stap:(i + 1) * stap], vorm[1:]) for i in range(vorm[0])]
        return bouw(self._lijst_plat(), list(self.shape))

    def copy(self):
        return ndarray(self.shape, self._lijst_plat(), self.dtype)

    def astype(self, dtype):
        dt = _dtype_van(dtype)
        return ndarray(self.shape, [dt.conv(x) for x in self._lijst_plat()], dt)

    def reshape(self, *vorm):
        if len(vorm) == 1 and isinstance(vorm[0], (tuple, list)):
            vorm = tuple(vorm[0])
        return ndarray(vorm, self._lijst_plat(), self.dtype)

    def flatten(self):
        return ndarray((self.size,), self._lijst_plat(), self.dtype)

    @property
    def T(self):
        if self.ndim != 2:
            return self.copy()
        r, k = self.shape
        d = self._lijst_plat()
        return ndarray((k, r), [d[i * k + j] for j in range(k) for i in range(r)], self.dtype)

    def transpose(self):
        return self.T

    # ---- statistiek ----
    def sum(self):
        return sum(self._lijst_plat())

    def max(self):
        return max(self._lijst_plat())

    def min(self):
        return min(self._lijst_plat())

    def mean(self):
        d = self._lijst_plat()
        return sum(d) / len(d)

    # ---- rekenen ----
    def _bewerking(self, ander, f, omgekeerd=False):
        a = self._lijst_plat()
        if isinstance(ander, (list, tuple)):
            ander = array(ander)
        if isinstance(ander, ndarray):
            b = ander._lijst_plat()
            if ander.shape != self.shape:
                if ander.size == 1:
                    b = b * len(a)
                else:
                    raise ValueError("operands could not be broadcast together with shapes "
                                     + str(self.shape) + " " + str(ander.shape))
            paren = zip(b, a) if omgekeerd else zip(a, b)
            uit = [f(x, y) for x, y in paren]
            dt = float64 if (self.dtype is float64 or ander.dtype is float64) else self.dtype
        else:
            uit = [f(ander, x) if omgekeerd else f(x, ander) for x in a]
            dt = float64 if (self.dtype is float64 or isinstance(ander, float)) else self.dtype
        if uit and isinstance(uit[0], bool):
            dt = _DType("bool", bool)
        elif dt is float64:
            uit = [float(x) for x in uit]
        return ndarray(self.shape, uit, dt)

    def __add__(self, o): return self._bewerking(o, lambda x, y: x + y)
    def __radd__(self, o): return self._bewerking(o, lambda x, y: x + y, True)
    def __sub__(self, o): return self._bewerking(o, lambda x, y: x - y)
    def __rsub__(self, o): return self._bewerking(o, lambda x, y: x - y, True)
    def __mul__(self, o): return self._bewerking(o, lambda x, y: x * y)
    def __rmul__(self, o): return self._bewerking(o, lambda x, y: x * y, True)
    def __floordiv__(self, o): return self._bewerking(o, lambda x, y: x // y)

    def __truediv__(self, o):
        r = self._bewerking(o, lambda x, y: x / y)
        return r.astype(float64)

    def __eq__(self, o): return self._bewerking(o, lambda x, y: x == y)
    def __gt__(self, o): return self._bewerking(o, lambda x, y: x > y)
    def __lt__(self, o): return self._bewerking(o, lambda x, y: x < y)

    def __bool__(self):
        if self.size != 1:
            raise ValueError("The truth value of an array with more than one element is ambiguous. "
                             "Use a.any() or a.all()")
        return bool(self._lijst_plat()[0])

    def all(self):
        return all(self._lijst_plat())

    def any(self):
        return any(self._lijst_plat())

    # ---- tonen (zoals NumPy, voor kleine arrays) ----
    def _tekst_el(self, x):
        if self.dtype is float64:
            if float(x) == int(x):
                return str(int(x)) + "."
            return repr(float(x))
        if isinstance(x, bool):
            return str(x)
        return str(x)

    def __str__(self):
        if self.ndim == 0:
            return self._tekst_el(self._data[0])
        teksten = [self._tekst_el(x) for x in self._lijst_plat()]
        breedte = max(len(t) for t in teksten) if teksten else 0
        teksten = [t.rjust(breedte) for t in teksten]

        def bouw(d, vorm, diepte):
            if len(vorm) == 1:
                return "[" + " ".join(d) + "]"
            stap = len(d) // vorm[0] if vorm[0] else 0
            delen = [bouw(d[i * stap:(i + 1) * stap], vorm[1:], diepte + 1) for i in range(vorm[0])]
            scheiding = "\n" * (len(vorm) - 1) + " " * (diepte + 1)
            return "[" + scheiding.join(delen) + "]"
        return bouw(teksten, list(self.shape), 0)

    def __repr__(self):
        return "array(" + str(self.tolist()) + ")"


class _Aanzicht(ndarray):
    """Een stuk van een array (rij, kolom, slice) dat de gegevens deelt,
    zodat m[r][k] = waarde en rij = m[r]; rij[k] = ... de matrix aanpassen."""

    def __init__(self, ouder, posities, vorm):
        self._ouder = ouder
        self._pos = posities
        self.shape = tuple(vorm)
        self.dtype = ouder.dtype

    def _lijst_plat(self):
        d = self._ouder._data
        return [d[p] for p in self._pos]

    def __getitem__(self, sleutel):
        per_as, vorm = self._norm_index(sleutel)
        lokaal = self._posities(per_as)
        pos = [self._pos[i] for i in lokaal]
        if not vorm:
            return self._ouder._data[pos[0]]
        return _Aanzicht(self._ouder, pos, vorm)

    def __setitem__(self, sleutel, waarde):
        per_as, vorm = self._norm_index(sleutel)
        lokaal = self._posities(per_as)
        self._ouder._schrijf([self._pos[i] for i in lokaal], vorm, waarde)

    @property
    def _data(self):
        return self._lijst_plat()


# ---- functies van de module ----
def _maak(vorm, waarde, dtype):
    if isinstance(vorm, int):
        vorm = (vorm,)
    vorm = tuple(int(v) for v in vorm)
    dt = _dtype_van(dtype)
    n = 1
    for v in vorm:
        n *= v
    return ndarray(vorm, [dt.conv(waarde)] * n, dt)


def zeros(vorm, dtype=None):
    return _maak(vorm, 0, dtype)


def ones(vorm, dtype=None):
    return _maak(vorm, 1, dtype)


def full(vorm, waarde, dtype=None):
    if dtype is None:
        dtype = float64 if isinstance(waarde, float) else int64
    return _maak(vorm, waarde, dtype)


def zeros_like(a, dtype=None):
    return _maak(a.shape, 0, dtype or a.dtype)


def array(x, dtype=None):
    if isinstance(x, ndarray):
        d = x._lijst_plat()
        dt = _dtype_van(dtype) if dtype is not None else x.dtype
        return ndarray(x.shape, [dt.conv(v) for v in d], dt)
    vorm = _vorm_van(x)
    plat = []
    _plat(x, plat)
    if dtype is None:
        dt = float64 if any(isinstance(v, float) for v in plat) else int64
    else:
        dt = _dtype_van(dtype)
    return ndarray(vorm, [dt.conv(v) for v in plat], dt)


def copy(a):
    return array(a)


def transpose(a):
    return array(a).T


def flipud(a):
    return array(a)[::-1]


def fliplr(a):
    return array(a)[:, ::-1]


def shape(a):
    return array(a).shape


def arange(start, stop=None, step=1):
    if stop is None:
        start, stop = 0, start
    waarden = []
    x = start
    while (step > 0 and x < stop) or (step < 0 and x > stop):
        waarden.append(x)
        x += step
    return array(waarden)


def linspace(start, stop, num=50):
    if num == 1:
        return array([float(start)])
    stap = (stop - start) / (num - 1)
    return array([float(start + i * stap) for i in range(num)])


def sqrt(x):
    import math
    if isinstance(x, ndarray):
        return ndarray(x.shape, [math.sqrt(v) for v in x._lijst_plat()], float64)
    return math.sqrt(x)


pi = 3.141592653589793


# ---- PIL.Image ----
GETOOND = []


class _Beeld:
    def __init__(self, mode, kanalen, breedte, hoogte):
        self.mode = mode
        self._kanalen = kanalen
        self.size = (breedte, hoogte)
        self.width = breedte
        self.height = hoogte

    def show(self, *args, **kwargs):
        GETOOND.append(self)

    def save(self, *args, **kwargs):
        GETOOND.append(self)

    def pixels(self):
        """Lijst van (r, g, b) per pixel, rij per rij."""
        if self.mode == "RGB":
            r, g, b = self._kanalen
            return list(zip(r, g, b))
        k = self._kanalen[0]
        return [(v, v, v) for v in k]


class _ImageModule:
    def fromarray(self, a, mode=None):
        if not isinstance(a, ndarray):
            a = array(a)
        if a.ndim == 2:
            h, w = a.shape
            return _Beeld("L", [[_naar_uint8(v) for v in a._lijst_plat()]], w, h)
        if a.ndim == 3 and a.shape[2] == 3:
            h, w = a.shape[0], a.shape[1]
            d = a._lijst_plat()
            return _Beeld("RGB", [[_naar_uint8(v) for v in d[c::3]] for c in range(3)], w, h)
        raise TypeError("Cannot handle this data type: " + str(a.shape))

    def merge(self, mode, banden):
        if mode != "RGB" or len(banden) != 3:
            raise ValueError("wrong number of bands")
        maten = set(b.size for b in banden)
        if len(maten) != 1:
            raise ValueError("images do not match")
        w, h = banden[0].size
        return _Beeld("RGB", [b._kanalen[0] for b in banden], w, h)

    def new(self, mode, size, kleur=0):
        w, h = size
        if mode == "RGB":
            if isinstance(kleur, int):
                kleur = (kleur, kleur, kleur)
            return _Beeld("RGB", [[kleur[c]] * (w * h) for c in range(3)], w, h)
        return _Beeld("L", [[kleur] * (w * h)], w, h)


Image = _ImageModule()

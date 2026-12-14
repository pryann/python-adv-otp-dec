# 02. Függvények haladó technikái 1 – gyakorló feladatok

Három rövid feladat a modul gyakorlásához.

### 1. Saját szorzófüggvény (5–10 perc)

**Cél:** A closure működésének gyakorlása.

**Feladat:** Írj `make_multiplier(factor)` függvényt, amely egy új függvényt ad vissza. A visszaadott függvény a kapott számot szorozza meg az eltárolt `factor` értékkel. Hozz létre külön kétszerező és háromszorozó függvényt; ne használj globális változót.

**Ellenőrzés:** A kétszerező `5` bemenetre `10`, a háromszorozó ugyanarra `15` eredményt ad. A kétszerező ezután is `10`-et ad `5`-re.

### 2. Új lista mellékhatás nélkül (5–10 perc)

**Cél:** Tiszta függvény írása a bemenet módosítása nélkül.

**Feladat:** Írj `add_one(numbers)` függvényt, amely új listában adja vissza a bemeneti számokat eggyel növelve. Próbáld ki a `[2, 4, 6]` listával, és a hívás előtt, valamint után is írd ki az eredeti listát. Üres listával is hívd meg.

**Ellenőrzés:** Az eredmény `[3, 5, 7]`, az eredeti lista továbbra is `[2, 4, 6]`. Üres bemenetre az eredmény `[]`.

### 3. Csak a pozitív számok (5–10 perc)

**Cél:** Szűrés `filter` és egy rövid `lambda` segítségével.

**Feladat:** A `[-3, 0, 4, -1, 7, 2]` listából válogasd ki a nullánál nagyobb számokat `filter` használatával. A feltételt `lambda` függvénnyel add meg, az eredményt alakítsd listává. Próbáld ki a megoldást a `[-2, 0]` listán is.

**Ellenőrzés:** Az első eredmény `[4, 7, 2]`, a második `[]`. A nulla egyik eredménybe sem kerülhet be.

# 03. Függvények haladó technikái 2 – gyakorló feladatok

Három rövid feladat a modul gyakorlásához.

### 1. Tetszőleges számú összeadandó (5–10 perc)

**Cél:** Változó számú pozicionális argumentum fogadása `*args` segítségével.

**Feladat:** Írj `total(*numbers)` függvényt, amely összeadja a kapott számokat. Hívd meg nulla, egy és három argumentummal. Ezután add át neki a `[4, 6, 10]` lista elemeit argumentumkibontással. A függvény az eredményt adja vissza, ne csak kiírja.

**Ellenőrzés:** `total()` eredménye `0`, `total(7)` eredménye `7`, `total(2, 3, 5)` eredménye `10`, a kibontott listáé `20`.

### 2. Felülírható beállítások (5–10 perc)

**Cél:** Nevesített argumentumok fogadása `**kwargs` segítségével.

**Feladat:** Írj `make_settings(**options)` függvényt. Minden híváskor induljon a `{"theme": "light", "language": "hu"}` alapbeállításokból, majd a kapott opciókkal frissítse ezt a szótárat. Térjen vissza a kész beállításokkal. Hívd meg `theme="dark"` argumentummal, majd argumentum nélkül.

**Ellenőrzés:** Az első eredmény `{"theme": "dark", "language": "hu"}`, a második `{"theme": "light", "language": "hu"}`. Az egyik hívás nem módosítja a másik alapbeállításait.

### 3. Naplózó dekorátor (5–10 perc)

**Cél:** A dekorált függvény visszatérési értékének megőrzése.

**Feladat:** Írj `log_call` dekorátort, amely a becsomagolt függvény hívása előtt kiírja: `Hívás`. A wrapper továbbítsa a pozicionális és nevesített argumentumokat, majd adja vissza a függvény eredményét. Dekorálj vele egy `add(a, b)` összeadó függvényt, és írd ki az `add(2, b=3)` eredményét.

**Ellenőrzés:** Először `Hívás`, majd `5` jelenik meg. Az összeadás visszatérési értéke `5`, nem `None`.
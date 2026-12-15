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


# 04. Párhuzamos programozás – szálak – gyakorló feladatok

Három rövid feladat a modul gyakorlásához.

### 1. Várd meg mindkét szálat! (5–10 perc)

**Cél:** Szálak indítása és bevárása `join` segítségével.

**Feladat:** Írj `task(name)` függvényt, amely `0.1` másodperc várakozás után kiírja a nevét. Indíts két `Thread` példányt `"A"` és `"B"` névvel. Mindkettőt indítsd el, mielőtt várakozni kezdenél rájuk. A főprogram csak mindkét szál befejezése után írja ki: `Kész`.

**Ellenőrzés:** `A` és `B` egyaránt egyszer jelenik meg, tetszőleges sorrendben. A `Kész` mindig az utolsó sor.

### 2. Eredmények a szálkészletből (5–10 perc)

**Cél:** Egy `Future` eredményének lekérése.

**Feladat:** Készíts `square(number)` függvényt, amely visszaadja a szám négyzetét. Egy `ThreadPoolExecutor(max_workers=2)` segítségével, `submit` hívásokkal dolgozd fel a `[2, 3, 4]` számokat. A kapott Future objektumokat tárold listában, majd a beküldés sorrendjében kérd le a `result()` értékeiket.

**Ellenőrzés:** Az összegyűjtött lista `[4, 9, 16]`. Az eredmények sorrendjét a lekérés sorrendje biztosítja, a feladatok befejezési sorrendjétől függetlenül.

### 3. Közös számláló zárolással (5–10 perc)

**Cél:** Közös adat módosításának védelme `Lock` segítségével.

**Feladat:** Indíts két szálat, amelyek ugyanazt a kezdetben `0` értékű számlálót növelik, fejenként ezerszer. Egyetlen közös `Lock` objektumot használj, és minden növelést `with lock:` blokkon belül végezz. A főprogram várja meg mindkét szálat, majd írja ki a számlálót.

**Ellenőrzés:** A végső érték `2000`. Mutasd meg, melyik kódrészlet a kritikus szakasz, és mondd el, miért ugyanazt a zárat használja mindkét szál.

# 06. Párhuzamos programozás – multiprocessing – gyakorló feladatok

Három rövid feladat a modul gyakorlásához.

Windows alatt külön `.py` fájlokból futtasd a megoldásokat. A munkafüggvényeket modul szinten definiáld, a folyamatokat indító kód pedig az `if __name__ == "__main__":` blokkba kerüljön.

### 1. Két külön folyamat (5–10 perc)

**Cél:** Folyamatok indítása és befejezésük megvárása.

**Feladat:** Írj `worker(name)` függvényt, amely kiírja: `<név> kész`. Hozz létre két `multiprocessing.Process` példányt `A` és `B` argumentummal. Előbb indítsd el mindkettőt, majd mindkettőn hívd meg a `join()` metódust. Ezután a főfolyamat írja ki: `Vége`.

**Ellenőrzés:** Az `A kész` és a `B kész` egyszer-egyszer jelenik meg, tetszőleges sorrendben. A `Vége` csak mindkét folyamat befejezése után jelenik meg.

### 2. Négyzetek folyamattal (5–10 perc)

**Cél:** Adatok feldolgozása a `multiprocessing.Pool.map()` segítségével.

**Feladat:** Írj `square(number)` függvényt. Egy két munkafolyamatot használó poollal számítsd ki az `[1, 2, 3, 4]` elemeinek négyzetét. A poolt `with` blokkban kezeld, az eredménylistát a főfolyamat írja ki.

**Ellenőrzés:** Az eredmény `[1, 4, 9, 16]`, az eredeti bemenet sorrendjében. Ennél a kis feladatnál a gyorsulás nem elvárás.

### 3. Befejeződő munkák eredménye (5–10 perc)

**Cél:** Eredmények átvétele `Future` objektumokból.

**Feladat:** Írj `cube(number)` függvényt. Egy `with` blokkban kezelt `ProcessPoolExecutor` segítségével, külön `submit()` hívásokkal indítsd el a `2`, `3` és `4` köbének kiszámítását. Az `as_completed()` által visszaadott future-ök eredményét gyűjtsd listába a `result()` metódussal, majd rendezetten írd ki.

**Ellenőrzés:** A rendezett lista `[8, 27, 64]`. A munkák befejezési sorrendjére ne építs.


# 05. Párhuzamos programozás – asyncio – gyakorló feladatok

Három rövid feladat a modul gyakorlásához.

### 1. Késleltetett köszönés (5–10 perc)

**Cél:** Korutin meghívása és az eredmény megvárása az `await` használatával.

**Feladat:** Írj `greet(name)` aszinkron függvényt, amely `asyncio.sleep(0.2)` segítségével vár, majd visszaad egy köszönést. Egy aszinkron `main()` függvényben várd meg a `greet("Anna")` eredményét, és írd ki. A programot `asyncio.run()` indítsa.

**Ellenőrzés:** A kimenet `Szia, Anna!`. A köszönést a függvény visszaadja, a `main()` írja ki.

### 2. Két feladat elindítása (5–10 perc)

**Cél:** Feladatok ütemezése az `asyncio.create_task()` használatával.

**Feladat:** Írj `work(name)` korutint: írja ki a nevet és az `indul` szót, várjon `asyncio.sleep(0.2)` segítségével, majd írja ki a nevet és a `kész` szót. A `main()` hozzon létre két taskot `A` és `B` névvel, mielőtt bármelyiket megvárná. Várja meg mindkettőt, végül írja ki: `Minden kész`.

**Ellenőrzés:** Mindkét indulás megjelenik az első befejezés előtt; a `Minden kész` az utolsó sor. Az A és B közötti pontos sorrend nem követelmény.

### 3. Eredmények összegyűjtése (5–10 perc)

**Cél:** Több korutin eredményének összegyűjtése az `asyncio.gather()` használatával.

**Feladat:** Írj `double(number)` korutint, amely rövid aszinkron várakozás után visszaadja a kapott szám kétszeresét. A `[3, 1, 2]` elemeiből készíts korutinokat, majd egyetlen `gather()` hívással várd meg őket. Írd ki az összegyűjtött eredménylistát.

**Ellenőrzés:** Az eredmény `[6, 2, 4]`: a lista a `gather()` számára átadott korutinok sorrendjét követi.

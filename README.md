# CENG113 Project 02 – Battle Robot Combat Simulator (G01)

Oyuncunun kontrol ettiği bir robotun, 20×20'lik bir savaş alanında iki yapay zekâ robotuna karşı savaştığı, tur tabanlı bir konsol simülatörü. Ödev metni: `CENG113 Project02.pdf`.

Çalıştırma:

```bash
python CENG113_G01_Project2.py
```

Şu anki durum: dosya sadece **iskelet**. Her fonksiyonda bir docstring ve `pass` var. Kodu biz yazıyoruz. Docstring'ler her fonksiyonun ne yapması gerektiğini adım adım anlatıyor.

## Görev dağılımı

| # | Fonksiyon | Sorumlu |
|---|---|---|
| 1 | `create_battlefield(width, height)` | Çağan |
| 2 | `create_robot(name, team, controller, x, y, weapons)` | Almina |
| 3 | `calculate_distance(x1, y1, x2, y2)` | Yunus |
| 4 | `move_robot(robot, new_x, new_y, battlefield)` | Eren |
| 5 | `take_damage(robot, damage)` | Çağan |
| 6 | `fire_weapon(attacker, target_x, target_y, weapon_index, battlefield)` | Almina |
| 7 | `is_eliminated(robot, battlefield)` | Yunus |
| 8 | `get_active_robots(battlefield)` | Eren |
| 9 | `print_battlefield(battlefield)` | Çağan |
| 10 | `player_turn(robot, battlefield)` | Almina |
| 11 | `ai_turn(robot, battlefield)` | Yunus |
| 12 | `check_game_status(battlefield, player_robot)` | Eren |
| 13 | `run_simulation()` | Çağan |
| H | `is_inside_battlefield(x, y, battlefield)` | Yunus |
| H | `get_robot_at(x, y, battlefield)` | Eren |
| H | `get_hostile_robots(robot, battlefield)` | Yunus |
| H | `get_int_input(prompt, min_value, max_value)` | Almina |
| H | `select_player_weapons(arsenal)` | Eren |
| H | `select_ai_weapons(arsenal)` | Eren |

H = yardımcı fonksiyon (ödevde zorunlu değil, iş yükünü dengelemek için eklendi).

Her fonksiyonun `def` satırının hemen üstünde sorumlunun etiketi var (`# cagan`, `# almina`, `# yunus`, `# eren`). Kendi fonksiyonlarını bulmak için:

```bash
grep -n -A1 "# yunus" CENG113_G01_Project2.py
```

## Ödev kuralları (özet)

- **Tek dosya**: program başka hiçbir `.py` dosyasına ihtiyaç duymadan çalışmalı.
- **Sadece `import random`**. `math` da yasak; karekök için `** 0.5` kullanılacak.
- **`class` yok**, nesne yönelimli programlama yok. Robot, silah ve savaş alanı dictionary; listeler robotları ve silahları tutar.
- 13 zorunlu fonksiyonun **adı, parametreleri ve dönüş değeri değiştirilmez**. Hepsi dosyanın en üst seviyesinde tanımlı kalır.
- Silah istatistikleri ve savaş kuralları değiştirilmez.
- **Yorum zorunlu**: yorumsuz teslimde puan kırılıyor.
- **Repo private kalacak**: gruplar arası kod paylaşımı yasak.
- Dosya `if __name__ == "__main__": run_simulation()` ile bitiyor, bu blok değişmeyecek.

## Bağımlılıklar (kim kimin fonksiyonunu kullanıyor)

| Fonksiyon | Kullandığı fonksiyonlar |
|---|---|
| `is_eliminated` (Yunus) | `is_inside_battlefield` (Yunus) |
| `get_robot_at` (Eren) | `is_eliminated` (Yunus) |
| `get_active_robots` (Eren) | `is_eliminated` (Yunus) |
| `get_hostile_robots` (Yunus) | `get_active_robots` (Eren) |
| `move_robot` (Eren) | `calculate_distance` (Yunus), `get_robot_at` (Eren) |
| `fire_weapon` (Almina) | `is_inside_battlefield`, `calculate_distance` (Yunus), `get_robot_at` (Eren), `take_damage` (Çağan) |
| `check_game_status` (Eren) | `is_eliminated` (Yunus), `get_active_robots` (Eren) |
| `select_player_weapons` (Eren) | `get_int_input` (Almina) |
| `player_turn` (Almina) | `get_int_input`, `fire_weapon` (Almina), `move_robot` (Eren) |
| `ai_turn` (Yunus) | `get_hostile_robots`, `calculate_distance` (Yunus), `fire_weapon` (Almina), `move_robot` (Eren) |
| `print_battlefield` (Çağan) | `is_eliminated` (Yunus) |
| `run_simulation` (Çağan) | hepsi |

Önerilen yazma sırası (bağımlılığı az olanlar önce):

1. `calculate_distance`, `is_inside_battlefield`, `create_battlefield`, `create_robot`
2. `is_eliminated`, `get_robot_at`, `get_active_robots`, `get_hostile_robots`
3. `take_damage`, `move_robot`, `fire_weapon`, `check_game_status`, `print_battlefield`
4. `get_int_input`, `select_player_weapons`, `select_ai_weapons`
5. En son: `player_turn`, `ai_turn`, `run_simulation`

## Kontrol scripti

`spec_checks.py` teslim edilmeyecek. Sadece ödev metnindeki bilinen değerleri kontrol eder: başlangıç istatistikleri, mesafe, 940/325/0 hasar örneği, eleme, hareket ve menzil.

```bash
python3 spec_checks.py
```

Gövdeler şu an `pass` olduğu için çoğu kontrol **FAIL** verir. Bu beklenen durum. Fonksiyonlar yazıldıkça PASS sayısı artmalı.

## Çalışma akışı

1. Herkes kendi branch'inde çalışır: `cagan`, `almina`, `yunus`, `eren`.
   ```bash
   git checkout yunus
   git pull origin main
   ```
2. **Sadece kendi fonksiyonlarının gövdesini** değiştir. İmzaları, sabitleri veya başkasının fonksiyonunu değiştirmek gerekiyorsa önce grupta konuşun.
3. Push etmeden önce `main`'deki son hali al:
   ```bash
   git pull origin main
   git push origin yunus
   ```
4. İşin bitince GitHub'da kendi branch'inden `main`'e Pull Request aç.

### Ekip arkadaşlarını repoya ekleme

Repo sahibi şu komutla ekler (`<kullanici>` yerine GitHub kullanıcı adı):

```bash
gh api -X PUT repos/ynskhrmn0/CENG113-Project2/collaborators/<kullanici> -f permission=push
```

Ya da GitHub'da: Settings → Collaborators → Add people.

## Teslimden önce

- [ ] Dosyanın başındaki öğrenci numaralarını doldur.
- [ ] `# cagan` gibi görev etiketlerini kaldırıp kaldırmamaya karar ver.
- [ ] Yorumların yeterli ve açık olduğunu kontrol et.
- [ ] Herkes **programın tamamını** anlatabiliyor mu? (ödev şartı)
- [ ] Project Guide ve AI Use Policy dosyalarını tekrar oku.
- [ ] `python CENG113_G01_Project2.py` ile en az bir maçı baştan sona oyna.
- [ ] Sadece `CENG113_G01_Project2.py` teslim edilecek (`spec_checks.py` ve README değil).

## Açık sorular

1. **"turbo" şartı**: Ödevde "en az bir silahın adında *turbo* geçmeli" yazıyor, ama dört silahın adı önceden verilmiş ve silah istatistikleri değiştirilemiyor. Asistanlara sorulacak.
2. **Dosya adı**: Örnekte `CENG113_G1_Project2.py` var. Biz `G01` kullandık (Project 1'deki gibi). Teyit edilecek.
3. **Yerinde hareket**: Robotun kendi bulunduğu kareye "hareket etmesi" (mesafe 0) geçerli bir hareket sayılacak mı? Grup karar verecek.

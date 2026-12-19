# .count(x)	сколько раз встречается x	"a@b@c".count("@") → 2
# .index(x)	индекс первого x (если нет, ошибка)	"john@gmail.com".index("@") → 4
# .find(x)	то же, но если нет, вернёт -1	"abc".find("@") → -1
# .strip()	убрать пробелы по краям	"  john  ".strip() → "john"
# .lower() / .upper()	регистр	"JoHn".lower() → "john"
# .replace(a, b)	заменить	"a-b".replace("-", "_") → "a_b"
# .split(x)	разрезать в список	"10-11-2024".split("-") → ['10', '11', '2024']
# .startswith(x) / .endswith(x)	начинается / заканчивается на	"app.log".endswith(".log") → True

name = "  john  "
name.strip()
print(name)          # "  john  " ← не изменилось!
name = name.strip()  # нужно сохранить результат
print(name)          # "john"

email = "  David@Domain.ORG  "
print(email.strip())
print(email.strip().lower())
print(email.count("@"))
print(email.strip().index("@"))
print(email.find("#"))
print("10-11-2024".split("-"))
print("server.log".endswith(".log"))

email = "david.smith@domain.org"
print(email.count("@") == 1)
print(email.index("@") < email.index("."))

email = "david.smith@domain.org"
at_pos = email.index("@")      # позиция @, должно быть 11
domain = email[at_pos +1:]          # срез, начинающийся с позиции @
print(at_pos)
print(domain)
print(domain.count(".") == 1)             # True, если есть точка
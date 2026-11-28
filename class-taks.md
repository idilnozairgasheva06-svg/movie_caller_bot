# 🎬 Class Task (TZ): "Kino Bot" with aiogram 3

> 🇬🇧 [English](#-english) · 🇷🇺 [Русский](#-русский) · 🇹🇯 [Тоҷикӣ](#-тоҷикӣ)
>
> ⏱ Time: ~60–80 minutes in class

---

## 🇬🇧 English

### Idea
Build a bot that helps users **pick a movie**: choose a genre, see movies, read a short description, and send feedback to the admin.

### Technical requirements

**Step 1 — `/start` (10 min)**
- Greet the user: `Hello, <b>Name</b>! 🎬 I will help you choose a movie.`
- Reply keyboard (2 rows):
  `🎞 Genres` · `🔥 Top 3`
  `✍️ Feedback` · `❓ Help`
- Send the admin: *"New user: Name (@username, ID: ...)"*.

**Step 2 — Genres with inline buttons (15 min)**
- `🎞 Genres` → inline keyboard:
  `😂 Comedy`, `👻 Horror`, `🚀 Sci-Fi`, `🧸 Cartoons`
  (callback_data: `comedy`, `horror`, `scifi`, `cartoon`).
- Each genre → a list of 3 movies with year and rating, for example:
  `1. Home Alone (1990) ⭐ 7.7`

**Step 3 — Movie details (15 min)**
- Under the genre list, add an inline button for each movie.
  callback_data example: `movie_home_alone`.
- Pressing it → send the movie description, and use `<b>` for the title and `<i>` for the genre.
- Hint: `@dp.callback_query(F.data == 'movie_home_alone')`
- Always call `await call.answer()` at the end so the button stops "loading".

**Step 4 — Top 3 (5 min)**
- `🔥 Top 3` → send your 3 favourite movies with HTML formatting.

**Step 5 — Feedback (10 min)**
- `✍️ Feedback` → bot says: *"Write your feedback, start with the word `feedback:`"*.
- Any message that starts with `feedback:` → forward the text to the admin and reply *"Thank you! ❤️"*.
- Hint: `F.text.lower().startswith('feedback:')`

**Step 6 — Filters and the end (10 min)**
- `❓ Help` or any message containing `help` → list what the bot can do.
- Message `popcorn` → bot replies with a **sticker** 🍿.
- Any other message → *"I don't understand 🤷 Use the buttons."* (handler `@dp.message()` goes **last**).

### ⭐ Extra (for fast students)
- `⬅️ Back` button that returns from the movie list to the genres with `call.message.edit_text(...)`.
- `🎲 Random movie` button: use `random.choice(movies)`.
- Store movies in a **dict** instead of writing every text by hand:
  ```python
  movies = {
      'comedy': ['Home Alone (1990) ⭐ 7.7', 'The Mask (1994) ⭐ 6.9', ...],
      'horror': [...],
  }
  ```
  Then one handler works for all genres: `@dp.callback_query(F.data.in_(movies.keys()))`.

### Done when ✅
- [ ] The bot starts without errors
- [ ] All 4 reply buttons work
- [ ] All 4 genres open a movie list
- [ ] Movie details open with an inline button
- [ ] Feedback reaches the admin
- [ ] Unknown messages get an answer
- [ ] Each function has its own clear name and the token is **not** shown to anyone

---

## 🇷🇺 Русский

### Идея
Создать бота, который помогает **выбрать фильм**: выбрать жанр, посмотреть фильмы, прочитать описание и отправить отзыв админу.

### Техническое задание

**Шаг 1 — `/start` (10 мин)**
- Поприветствуй пользователя: `Привет, <b>Имя</b>! 🎬 Я помогу тебе выбрать фильм.`
- Reply-клавиатура (2 ряда):
  `🎞 Жанры` · `🔥 Топ 3`
  `✍️ Отзыв` · `❓ Помощь`
- Отправь админу: *«Новый пользователь: Имя (@username, ID: ...)»*.

**Шаг 2 — Жанры через inline-кнопки (15 мин)**
- `🎞 Жанры` → inline-клавиатура:
  `😂 Комедия`, `👻 Ужасы`, `🚀 Фантастика`, `🧸 Мультфильмы`
  (callback_data: `comedy`, `horror`, `scifi`, `cartoon`).
- Каждый жанр → список из 3 фильмов с годом и рейтингом, например:
  `1. Один дома (1990) ⭐ 7.7`

**Шаг 3 — Подробнее о фильме (15 мин)**
- Под списком жанра добавь inline-кнопку для каждого фильма.
  Пример callback_data: `movie_home_alone`.
- При нажатии → отправь описание фильма: название в `<b>`, жанр в `<i>`.
- Подсказка: `@dp.callback_query(F.data == 'movie_home_alone')`
- В конце всегда вызывай `await call.answer()`, чтобы кнопка перестала «грузиться».

**Шаг 4 — Топ 3 (5 мин)**
- `🔥 Топ 3` → отправь 3 своих любимых фильма с HTML-форматированием.

**Шаг 5 — Отзыв (10 мин)**
- `✍️ Отзыв` → бот пишет: *«Напишите отзыв, начните со слова `отзыв:`»*.
- Любое сообщение, которое начинается с `отзыв:` → перешли текст админу и ответь *«Спасибо! ❤️»*.
- Подсказка: `F.text.lower().startswith('отзыв:')`

**Шаг 6 — Фильтры и конец (10 мин)**
- `❓ Помощь` или любое сообщение со словом `помощь` → список того, что умеет бот.
- Сообщение `попкорн` → бот отвечает **стикером** 🍿.
- Любое другое сообщение → *«Я не понимаю 🤷 Используйте кнопки.»* (обработчик `@dp.message()` ставится **последним**).

### ⭐ Дополнительно (для тех, кто быстро справился)
- Кнопка `⬅️ Назад`: возвращает из списка фильмов к жанрам через `call.message.edit_text(...)`.
- Кнопка `🎲 Случайный фильм`: используй `random.choice(movies)`.
- Храни фильмы в **словаре**, а не пиши каждый текст вручную:
  ```python
  movies = {
      'comedy': ['Один дома (1990) ⭐ 7.7', 'Маска (1994) ⭐ 6.9', ...],
      'horror': [...],
  }
  ```
  Тогда один обработчик работает для всех жанров: `@dp.callback_query(F.data.in_(movies.keys()))`.

### Готово, когда ✅
- [ ] Бот запускается без ошибок
- [ ] Все 4 reply-кнопки работают
- [ ] Все 4 жанра открывают список фильмов
- [ ] Описание фильма открывается по inline-кнопке
- [ ] Отзыв приходит админу
- [ ] На неизвестные сообщения есть ответ
- [ ] У каждой функции своё понятное имя, токен **никому не показан**

---

## 🇹🇯 Тоҷикӣ

### Ғоя
Боте созед, ки ба корбар дар **интихоби филм** кӯмак мекунад: жанрро интихоб кардан, филмҳоро дидан, тавсифи кӯтоҳро хондан ва ба админ фикру мулоҳиза фиристодан.

### Супориши техникӣ

**Қадами 1 — `/start` (10 дақ)**
- Корбарро хайрмақдам гӯед: `Салом, <b>Ном</b>! 🎬 Ман ба шумо дар интихоби филм кӯмак мекунам.`
- Клавиатураи reply (2 қатор):
  `🎞 Жанрҳо` · `🔥 Топ 3`
  `✍️ Фикр` · `❓ Ёрӣ`
- Ба админ фиристед: *«Корбари нав: Ном (@username, ID: ...)»*.

**Қадами 2 — Жанрҳо бо тугмаҳои inline (15 дақ)**
- `🎞 Жанрҳо` → клавиатураи inline:
  `😂 Мазҳака`, `👻 Даҳшат`, `🚀 Фантастика`, `🧸 Мултфилм`
  (callback_data: `comedy`, `horror`, `scifi`, `cartoon`).
- Ҳар жанр → рӯйхати 3 филм бо сол ва рейтинг, масалан:
  `1. Танҳо дар хона (1990) ⭐ 7.7`

**Қадами 3 — Маълумот дар бораи филм (15 дақ)**
- Дар зери рӯйхати жанр барои ҳар филм тугмаи inline илова кунед.
  Мисоли callback_data: `movie_home_alone`.
- Ҳангоми пахш → тавсифи филмро фиристед: номро дар `<b>`, жанрро дар `<i>` нависед.
- Маслиҳат: `@dp.callback_query(F.data == 'movie_home_alone')`
- Дар охир ҳамеша `await call.answer()`-ро даъват кунед, то тугма «боркунӣ»-ро бас кунад.

**Қадами 4 — Топ 3 (5 дақ)**
- `🔥 Топ 3` → 3 филми дӯстдоштаи худро бо форматкунии HTML фиристед.

**Қадами 5 — Фикру мулоҳиза (10 дақ)**
- `✍️ Фикр` → бот мегӯяд: *«Фикри худро нависед, бо калимаи `фикр:` оғоз кунед»*.
- Ҳар паёме, ки бо `фикр:` оғоз мешавад → матнро ба админ фиристед ва ҷавоб диҳед: *«Ташаккур! ❤️»*.
- Маслиҳат: `F.text.lower().startswith('фикр:')`

**Қадами 6 — Филтрҳо ва анҷом (10 дақ)**
- `❓ Ёрӣ` ё ҳар паёме, ки калимаи `ёрӣ` дорад → рӯйхати имкониятҳои бот.
- Паёми `попкорн` → бот бо **стикер** ҷавоб медиҳад 🍿.
- Ҳар паёми дигар → *«Ман намефаҳмам 🤷 Аз тугмаҳо истифода баред.»* (handler-и `@dp.message()` **охирин** меистад).

### ⭐ Иловагӣ (барои онҳое, ки зуд тамом карданд)
- Тугмаи `⬅️ Бозгашт`: аз рӯйхати филмҳо ба жанрҳо бо `call.message.edit_text(...)` бармегардонад.
- Тугмаи `🎲 Филми тасодуфӣ`: `random.choice(movies)`-ро истифода баред.
- Филмҳоро дар **луғат (dict)** нигоҳ доред, на ин ки ҳар матнро дастӣ нависед:
  ```python
  movies = {
      'comedy': ['Танҳо дар хона (1990) ⭐ 7.7', 'Ниқоб (1994) ⭐ 6.9', ...],
      'horror': [...],
  }
  ```
  Он гоҳ як handler барои ҳамаи жанрҳо кор мекунад: `@dp.callback_query(F.data.in_(movies.keys()))`.

### Тайёр аст, вақте ки ✅
- [ ] Бот бе хато оғоз мешавад
- [ ] Ҳамаи 4 тугмаи reply кор мекунанд
- [ ] Ҳамаи 4 жанр рӯйхати филмҳоро мекушоянд
- [ ] Тавсифи филм бо тугмаи inline кушода мешавад
- [ ] Фикру мулоҳиза ба админ мерасад
- [ ] Ба паёмҳои номаълум ҷавоб дода мешавад
- [ ] Ҳар функсия номи фаҳмои худро дорад, токен ба **ҳеҷ кас** нишон дода намешавад

---

🍿 **Good luck! · Удачи! · Барори кор!**
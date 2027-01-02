# md3-skill

![md3-skill](docs/images/banner.svg)

Скилл для кодинг-агентов: построение интерфейсов Material Design 3 из примитивов в любом стеке. Готовых компонентов и шаблонов экранов в скилле нет. Скилл определяет роли цвета, шкалы, анатомию компонентов, правила состояний и процедуру аудита. Интерфейс выводится под тулкит целевого проекта.

Статус: бета.

## Возможности

- Цвета по ролям вместо фиксированных значений, светлая и тёмная схемы из одного seed-цвета.
- Типографика, форма и отступы из шкал MD3. Базовый MD3 и M3 Expressive разведены как два режима.
- Компоненты выводятся из контейнера, контента, state layer, ripple, кольца фокуса и области нажатия, все состояния заданы.
- Expressive-формы с параметрами: волнистый прогресс, morphing loading indicator, press morph, spring-анимации, сегментированные списки.
- Scroll fields, пикеры даты и времени, connected text fields, карусели, switch и slider с анатомией и размерами, выводятся из примитивов в стеках, где их нет.
- Генерация схемы из seed-цвета в HCT, варианты tonal-spot, expressive и neutral, различия тонов спецификаций 2021 и 2025 названы прямо.
- Датированная таблица версий: стабильная и альфа ветки Compose Material3, заменённые базовые варианты и порядок перепроверки.
- Оценка готовых библиотек компонентов по реализации: использовать как есть, использовать и достраивать недостающее или отклонить.
- Аудит с оценками pass, partial и fail по категориям и скрипты на Python для проверки фиксированных цветов, контраста и значений вне шкал.

Скилл применим в любом стеке со скруглёнными прямоугольниками, текстом, полупрозрачными слоями и анимацией.

## Установка

```sh
npx skills add Zukioralian/md3-skill --skill md3
```

Claude Code, как marketplace плагинов:

```text
/plugin marketplace add Zukioralian/md3-skill
/plugin install md3@md3-skill
```

Codex и Cursor читают `.codex-plugin/plugin.json` и `.cursor-plugin/plugin.json` из корня репозитория.

Ручная установка из клона:

```sh
sh install.sh agents    # .agents/skills/md3 в текущем каталоге
sh install.sh claude    # ~/.claude/skills/md3
sh install.sh codex     # ~/.codex/skills/md3
sh install.sh cursor    # ~/.cursor/skills/md3
```

Либо скопировать `skills/md3/` в каталог скиллов используемого агента. Путь `.agents/skills/md3/` подходит большинству агентов.

## Источники

Официальная документация: [m3.material.io](https://m3.material.io), токены и каналы релизов Jetpack Compose Material3, material-color-utilities, WCAG. Сверено 2 января 2027 года. Наборы evals, методика и единственное измеренное сравнение лежат в [skills/md3/evals/RESULTS.md](skills/md3/evals/RESULTS.md).

Эталон живого приложения: [MargyT](https://git.narez.xyz/narezany/MargyT), канал [t.me/margytiktok](https://t.me/margytiktok).

## Ограничения

Скилл задаёт правила для модели и не обеспечивает их выполнение. Анимации требуют визуальной проверки. MD3 меняется со временем, в основном со стороны Expressive. Точные значения компонентов датированы 2 января 2027 года, стабильной частью является метод. Таблица версий и порядок перепроверки лежат в `skills/md3/references/currency-and-versions.md`.

## Лицензия

MIT. Проект не аффилирован с Google.

English version: [README.md](README.md)

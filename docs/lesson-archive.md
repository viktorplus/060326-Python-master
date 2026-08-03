# Архив учебных репозиториев

Актуальное состояние на 2026-08-03.

## Назначение

В вашем репозитории `viktorplus/060326-Python-master` хранятся независимые
снимки веток из двух внешних репозиториев:

| Источник | Адрес | Ветки в вашем репозитории |
|---|---|---|
| Преподаватель | `https://github.com/ibarbylev/060326-Python` | `teacher/*` |
| Hellwigio | `https://github.com/hellwigio/060326-Python` | `hellwig/*` |

Ваши `master`, `database` и остальные собственные ветки не используются как
источник для снимков и не изменяются этими Action.

## Текущее состояние

- В ветке `master` находятся ровно два workflow-файла.
- Оба Action запускаются только вручную (`workflow_dispatch`).
- Запусков по расписанию (`schedule`) нет.
- Репозиторий остаётся публичным форком `ibarbylev/060326-Python`.
- На GitHub сейчас сохранено 6 веток `teacher/*`.
- На GitHub сейчас сохранено 15 веток `hellwig/*`.
- Все 15 текущих веток репозитория Hellwigio уже скопированы; отсутствующих
  веток на момент проверки нет.

Файлы автоматизации:

| Файл | Action |
|---|---|
| `.github/workflows/archive-teacher-lesson.yml` | `1. Сохранить урок преподавателя (ibarbylev)` |
| `.github/workflows/copy-hellwig-branches.yml` | `2. Скопировать новые ветки hellwigio (вручную)` |

Старые строки на странице **Actions → All workflows** являются историей
запусков. Это не дополнительные workflow-файлы.

## 1. Снимок ветки преподавателя

Action получает актуальную ветку `master` непосредственно из
`ibarbylev/060326-Python` и сохраняет её в вашем репозитории.

### Запуск

1. Откройте ваш репозиторий на GitHub.
2. Перейдите в **Actions**.
3. Выберите **1. Сохранить урок преподавателя (ibarbylev)**.
4. Нажмите **Run workflow**.
5. Проверьте поле имени ветки.
6. Нажмите зелёную кнопку **Run workflow**.

Предлагаемый шаблон:

```text
teacher/YYYY-MM-DD-HHMMSSZ
```

Если оставить шаблон без изменений, Action подставит текущие дату и время UTC:

```text
teacher/2026-08-03-071236Z
```

Буква `Z` означает UTC. Можно ввести собственное имя. Если префикс
`teacher/` не указан, Action добавит его автоматически:

```text
database-lesson → teacher/database-lesson
```

### Новое и существующее имя

- Если указанной ветки нет, Action создаёт её.
- Если ветка уже существует, Action обновляет её текущим состоянием
  `ibarbylev/master`.
- Для обновления используется `--force-with-lease`: операция остановится,
  если ветка изменилась между проверкой и отправкой.

Таким образом, новое имя сохраняет отдельный снимок, а повторно использованное
имя заменяет прежний снимок преподавателя.

### Запуск через `gh`

Автоматическое имя:

```powershell
gh workflow run archive-teacher-lesson.yml `
  -f branch_name=teacher/YYYY-MM-DD-HHMMSSZ `
  --repo viktorplus/060326-Python-master
```

Собственное имя:

```powershell
gh workflow run archive-teacher-lesson.yml `
  -f branch_name=teacher/database-lesson `
  --repo viktorplus/060326-Python-master
```

## 2. Копирование новых веток Hellwigio

Action запускается вручную и не спрашивает имя ветки. Он выполняет следующие
действия:

1. Получает список всех веток `hellwigio/060326-Python`.
2. Получает список веток вашего репозитория.
3. Для каждой исходной ветки проверяет наличие `hellwig/<имя>`.
4. Копирует только отсутствующие ветки.

Пример:

```text
hellwigio: master-03-08
ваш репозиторий: hellwig/master-03-08
```

Повторный запуск безопасен:

- существующие `hellwig/*` не перезаписываются;
- дубликаты не создаются;
- удалённая у Hellwigio ветка остаётся в вашем репозитории;
- если новых веток нет, Action успешно завершится с `copied: 0`.

### Запуск через `gh`

```powershell
gh workflow run copy-hellwig-branches.yml `
  --repo viktorplus/060326-Python-master
```

## Аналогичные действия вручную через Git

Ниже приведены команды для PowerShell. Они выполняют те же основные операции,
что и GitHub Actions, но запускаются на вашем компьютере.

### Имена удалённых репозиториев

Проверить текущие адреса:

```powershell
git remote -v
```

В этом проекте используются:

| Remote | Назначение |
|---|---|
| `origin` | ваш репозиторий `viktorplus/060326-Python-master` |
| `upstream` | репозиторий преподавателя `ibarbylev/060326-Python` |
| `hellwig` | репозиторий `hellwigio/060326-Python` |

Если remote отсутствует в другой локальной копии, его достаточно добавить один
раз:

```powershell
git remote add upstream https://github.com/ibarbylev/060326-Python.git
git remote add hellwig https://github.com/hellwigio/060326-Python.git
```

- `remote add` регистрирует адрес под коротким локальным именем.
- Команда не скачивает ветки и не изменяет файлы.
- Повторно добавлять уже существующий remote не нужно.

### Скопировать `master` преподавателя под указанным именем

Сначала получить актуальный `master` преподавателя:

```powershell
git fetch upstream master
```

- `fetch` скачивает коммиты без объединения с текущей веткой.
- `upstream` указывает, откуда скачивать.
- `master` ограничивает получение нужной исходной веткой.
- Результат доступен локально как `upstream/master`.
- Ваш локальный `master` не изменяется.

Создать в вашем GitHub-репозитории новую ветку
`teacher/database-lesson`:

```powershell
git push origin "refs/remotes/upstream/master:refs/heads/teacher/database-lesson"
```

Разбор команды:

| Часть | Значение |
|---|---|
| `git push` | отправить ссылку и необходимые коммиты на сервер |
| `origin` | отправить в ваш GitHub-репозиторий |
| `refs/remotes/upstream/master` | источник: скачанный `master` преподавателя |
| `:` | разделитель `источник:назначение` |
| `refs/heads/teacher/database-lesson` | назначение: имя новой ветки на GitHub |

Короткая форма того же refspec:

```text
upstream/master → origin/teacher/database-lesson
```

Обычный `push` создаст отсутствующую ветку, но откажется небезопасно заменять
существующую историю.

### Обновить существующую ветку преподавателя

Сначала получить текущее состояние этой ветки из вашего GitHub:

```powershell
git fetch origin "refs/heads/teacher/database-lesson:refs/remotes/origin/teacher/database-lesson"
```

Затем выполнить защищённое обновление:

```powershell
git push --force-with-lease="refs/heads/teacher/database-lesson" origin "refs/remotes/upstream/master:refs/heads/teacher/database-lesson"
```

- `--force-with-lease` разрешает заменить историю только при ожидаемом
  состоянии удалённой ветки.
- Если кто-то изменил ветку после вашего `fetch`, отправка остановится.
- Это безопаснее, чем `--force`, но всё равно намеренно заменяет выбранную
  ветку. Не применяйте команду к `master` или веткам с собственной работой.

### Скопировать ветку Hellwigio под указанным именем

Допустим, исходная ветка называется `master-03-08`:

```powershell
git fetch hellwig master-03-08
git push origin "refs/remotes/hellwig/master-03-08:refs/heads/hellwig/master-03-08"
```

Здесь:

- `hellwig/master-03-08` — скачанный источник;
- `origin` — ваш GitHub-репозиторий;
- `hellwig/master-03-08` после двоеточия — имя ветки в вашем репозитории.

Можно выбрать другое целевое имя:

```powershell
git push origin "refs/remotes/hellwig/master-03-08:refs/heads/hellwig/lesson-03-08"
```

Action Hellwigio существующие ветки пропускает. Ручной обычный `push` тоже не
выполнит принудительную замену расходящейся истории без отдельного force-ключа.

### Скачать ваш репозиторий на новый компьютер

Полное первоначальное клонирование:

```powershell
git clone git@github.com:viktorplus/060326-Python-master.git
Set-Location 060326-Python-master
git fetch origin --prune
```

- `clone` создаёт локальный каталог, скачивает историю и настраивает `origin`.
- `Set-Location` переходит в каталог репозитория в PowerShell.
- `fetch` обновляет информацию о ветках.
- `--prune` удаляет только устаревшие ссылки `origin/*`; локальные ветки он не
  удаляет.

### Забрать новые ветки в существующую локальную копию

```powershell
git fetch origin --prune
```

Посмотреть снимки преподавателя:

```powershell
git branch -r --list "origin/teacher/*"
```

Посмотреть снимки Hellwigio:

```powershell
git branch -r --list "origin/hellwig/*"
```

- `branch -r` показывает remote-tracking ветки.
- `--list` включает фильтрацию по указанному шаблону.
- Кавычки не дают PowerShell самостоятельно обработать символ `*`.

Создать локальную ветку, связанную со снимком:

```powershell
git switch --create teacher/2026-08-03-071236Z --track origin/teacher/2026-08-03-071236Z
```

- `switch` переключает рабочую папку на другую ветку.
- `--create` или `-c` создаёт новую локальную ветку.
- `--track` связывает её с соответствующей веткой `origin`.
- После этого `git pull` и `git push` понимают ветку назначения без явного
  указания имени.

Если локальная ветка уже существует, безопасно получить только
fast-forward-обновление:

```powershell
git switch teacher/2026-08-03-071236Z
git fetch origin
git merge --ff-only origin/teacher/2026-08-03-071236Z
```

`--ff-only` запрещает автоматическое создание merge-коммита. Если истории
разошлись, Git остановится и ничего не перезапишет.

### Создать собственную рабочую ветку от скачанного снимка

Не рекомендуется писать учебное решение непосредственно в `teacher/*` или
`hellwig/*`: следующий снимок с тем же именем может иметь другую историю.
Создайте собственную ветку:

```powershell
git fetch origin
git switch --create database-work --no-track origin/teacher/2026-08-03-071236Z
```

- `database-work` — выбранное вами имя локальной рабочей ветки.
- `--no-track` не связывает её с архивной веткой преподавателя.
- Последний аргумент задаёт исходный коммит для новой ветки.

### Закоммитить и выгрузить изменения в свой репозиторий

Проверить текущую ветку и изменённые файлы:

```powershell
git status
```

Добавить нужный файл, создать коммит и отправить ветку:

```powershell
git add less_41__database/theory_02__pymysql.py
git commit -m "update database exercise"
git push --set-upstream origin database-work
```

- `git add` помещает выбранные изменения в staging area будущего коммита.
- `git commit -m` создаёт коммит в текущей локальной ветке; `-m` задаёт его
  сообщение.
- `git push` отправляет коммиты на GitHub.
- `--set-upstream`, или коротко `-u`, связывает локальную `database-work` с
  `origin/database-work`.
- При следующих отправках из этой ветки достаточно выполнить `git push`.

Незакоммиченные файлы команда `push` не отправляет. Перед переключением веток
всегда проверяйте `git status`.

## Можно ли отвязать репозиторий от fork network

Да. Текущий репозиторий является публичным форком
`ibarbylev/060326-Python`. На момент проверки его размер — 404 КиБ, дочерних
форков нет, поэтому он соответствует опубликованным GitHub условиям для
кнопки **Leave fork network**:

1. Откройте репозиторий `viktorplus/060326-Python-master` на GitHub.
2. Перейдите в **Settings → General**.
3. Прокрутите страницу до **Danger Zone**.
4. Выберите **Leave fork network** и подтвердите имя репозитория.

Официальная инструкция: [Detaching a fork](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/detaching-a-fork).

Перед выполнением учитывайте последствия:

- операция необратима, автоматически присоединить репозиторий обратно нельзя;
- Git-коммиты и их метаданные сохраняются;
- GitHub предупреждает, что не сохранятся связанные issues, pull requests,
  wiki, stars, watchers, comments, дочерние форки и другая метаинформация;
- локальные remote `upstream` и `hellwig` от этого не исчезнут: это обычные
  настройки `.git/config`, не зависящие от fork network;
- после отделения оба Action продолжат получать исходные репозитории по явно
  указанным URL.

Команда `git remote remove upstream` не отвязывает форк на GitHub. Она только
удаляет локальное короткое имя `upstream` из одной рабочей копии.

## Важные правила

- Не используйте **Sync fork → Discard commits**: это может заменить ваш
  `master` состоянием репозитория преподавателя и удалить workflow-файлы.
- Не используйте `git push --force` для собственных веток.
- Новое имя `teacher/*` создаёт отдельный снимок.
- Существующее имя `teacher/*` намеренно обновляется.
- Существующие ветки `hellwig/*` никогда не обновляются текущим Action.
- Workflow-файлы должны оставаться в ветке по умолчанию `master`, иначе кнопки
  ручного запуска могут исчезнуть со страницы Actions.

## Проверка результата

Последние запуски:

```powershell
gh run list --repo viktorplus/060326-Python-master --limit 10
```

Лог неудачного запуска:

```powershell
gh run view --repo viktorplus/060326-Python-master --log-failed
```

Текущее состояние локальных веток:

```powershell
git branch -vv
```

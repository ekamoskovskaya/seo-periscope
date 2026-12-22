[SEO Periscope](../README.ru.md) · [Все способы](../INSTALL.ru.md) · [English](claude-code.md)

# SEO Periscope by Moskovskaya · Claude Code

После запуска SEO Periscope отправьте `Меню` и выберите задачу по номеру. [Команды и примеры](../INSTALL.ru.md#команды)

Сравните стратегии конкурентов по позициям, видимости в поиске и ответам ИИ. Для примера без подключения к сети напишите «Демо стратегии».

Если у вас архив плагина Claude, распакуйте его и скопируйте папку `skills/seo-periscope` в `.claude/skills/` проекта. Начните новый чат. Для установки через каталог архив не нужен.

## Чат и терминал

Выберите один из двух вариантов в зависимости от того, где вы вводите команды.

**В чате Claude Code** отправьте эти строки по одной.

```text
/plugin marketplace add ekamoskovskaya/seo-periscope
/plugin install seo-periscope@seo-periscope-tools
```

**В обычном терминале** с установленным Claude Code выполните по очереди.

```sh
claude plugin marketplace add ekamoskovskaya/seo-periscope
claude plugin install seo-periscope@seo-periscope-tools
claude plugin list
```

Проверьте, что `seo-periscope@seo-periscope-tools` есть в списке установленных плагинов. В Claude Code начните новую сессию или выполните `/reload-plugins`. Наберите `/`, выберите навык SEO Periscope и отправьте [проверочное сообщение](../INSTALL.ru.md#проверка).

Если терминал сообщает `command not found: claude`, откройте [Claude в браузере](../docs/claude.ru.md) или проверьте [установку Claude Code](https://code.claude.com/docs/en/setup).

## Установка из папки

Скачайте [проект](https://github.com/ekamoskovskaya/seo-periscope) через **Code → Download ZIP** и распакуйте его. Выберите один вариант.

- **Только навык.** Скопируйте папку `seo-periscope` из [русской](../codex/ru/seo-periscope) или [английской](../plugins/seo-periscope/skills/seo-periscope) версии целиком в `.claude/skills/` своего проекта. Проверьте путь `.claude/skills/seo-periscope/SKILL.md`. Откройте новый чат в этом проекте.
- **Плагин.** В терминале откройте распакованную папку с README и выполните команды по очереди.

```sh
claude plugin marketplace add .
claude plugin install seo-periscope@seo-periscope-tools
```

## Через сообщение агенту

```text
Установи плагин SEO Periscope из https://github.com/ekamoskovskaya/seo-periscope и запусти демо на русском.
```

## Русский / English

По умолчанию SEO Periscope отвечает на русском, если вопрос задан по-русски, и на английском в остальных случаях. Чтобы выбрать язык для этого чата, отправьте `Русский / English`. В ответ на меню напишите **1** для русского или **2** для английского. Команда **Авто** вернет автоматический выбор.

[Проверить демо](../INSTALL.ru.md#проверка) · [Свой проект](../INSTALL.ru.md#свой-разбор) · [Решение проблем](../INSTALL.ru.md#если-что-то-пошло-не-так)

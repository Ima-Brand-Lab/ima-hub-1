## pagina-ficticia.html

pagina-ficticia.html:1 - `user-scalable=no` disables zoom; remove
pagina-ficticia.html:1 - `<html>` missing `lang`
pagina-ficticia.html:1 - `<head>` has no `<title>`
pagina-ficticia.html:2 - `outline:none` on `button:focus` without `:focus-visible` replacement
pagina-ficticia.html:2 - `transition: all` -> list properties
pagina-ficticia.html:3 - `<div onclick>` for action -> `<button>` (no keyboard handler/focus)
pagina-ficticia.html:3 - no hover state on clickable "Enviar"
pagina-ficticia.html:4 - `<img>` missing `alt`
pagina-ficticia.html:4 - `<img>` missing `width`/`height`
pagina-ficticia.html:5 - input lacks `<label>`/`aria-label` (placeholder is not a label)
pagina-ficticia.html:5 - paste blocked (`onpaste="return false"`); remove
pagina-ficticia.html:5 - email field: `type="email"`, `autocomplete="email"`, `name`, `spellcheck="false"`
pagina-ficticia.html:5 - placeholder should end with `…` and show example pattern
pagina-ficticia.html:6 - icon-only button missing `aria-label`
pagina-ficticia.html:6 - decorative `<svg>` missing `aria-hidden="true"`
pagina-ficticia.html:6 - button has no `hover:` state
pagina-ficticia.html:7 - `"Carregando..."` -> `"Carregando…"`
pagina-ficticia.html:7 - async loading text: add `aria-live="polite"`
pagina-ficticia.html:8 - no headings / `<main>` / skip link

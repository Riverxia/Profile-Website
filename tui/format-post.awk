# Convert blog Markdown to ANSI text for the terminal pager.
function trim(s) {
  sub(/^[[:space:]]+/, "", s)
  sub(/[[:space:]]+$/, "", s)
  return s
}
function prose(s) {
  while (match(s, /!?\[[^]]+\]\([^)]*\)/)) {
    label = substr(s, RSTART, RLENGTH)
    sub(/^!?\[/, "", label)
    sub(/\].*$/, "", label)
    s = substr(s, 1, RSTART - 1) label substr(s, RSTART + RLENGTH)
  }
  gsub(/\*\*|`/, "", s)
  if (s ~ /^\*[^*]+\*$/) s = substr(s, 2, length(s) - 2)
  return s
}
function wrapped(s, columns,    words, n, i, word, line, result) {
  n = split(trim(s), words, /[[:space:]]+/)
  for (i = 1; i <= n; i++) {
    word = words[i]
    if (line != "" && length(line) + length(word) + 1 > columns) {
      result = result line "\n"
      line = ""
    }
    while (length(word) > columns) {
      result = result substr(word, 1, columns) "\n"
      word = substr(word, columns + 1)
    }
    line = line (line == "" ? "" : " ") word
  }
  return result line
}
function wrap(s, indent,    prefix, text) {
  prefix = sprintf("%*s", indent, "")
  text = wrapped(s, width - indent)
  gsub(/\n/, "\n" prefix, text)
  print prefix text
}
function table_rule(    c, dashes) {
  printf "+"
  for (c = 1; c <= cols; c++) {
    dashes = sprintf("%*s", size[c] + 2, "")
    gsub(/ /, "-", dashes)
    printf "%s+", dashes
  }
  print ""
}
function print_table(    r, c, widest, total, lines, height, line, parts, color) {
  total = 3 * cols + 1
  for (c = 1; c <= cols; c++) total += size[c]
  while (total > width) {
    widest = 1
    for (c = 2; c <= cols; c++)
      if (size[c] > size[widest]) widest = c
    if (size[widest] <= 1) break
    size[widest]--
    total--
  }
  table_rule()
  for (r = 1; r <= rows; r++) {
    height = 1
    delete parts
    for (c = 1; c <= cols; c++) {
      lines = split(wrapped(table[r, c], size[c]), cell_lines, /\n/)
      if (lines > height) height = lines
      for (line = 1; line <= lines; line++) parts[c, line] = cell_lines[line]
    }
    for (line = 1; line <= height; line++) {
      printf "|"
      for (c = 1; c <= cols; c++) {
        color = r == 1 ? heading : c == 1 ? accent : ""
        printf " %s%-*s%s |", color, size[c], parts[c, line], (color == "" ? "" : reset)
      }
      print ""
    }
    if (r == 1) table_rule()
  }
  if (rows > 1) table_rule()
  delete table
  delete size
  rows = cols = 0
}
BEGIN { heading = "\033[1;93m"; accent = "\033[96m"; reset = "\033[0m" }
rows && $0 !~ /^[[:space:]]*\|/ { print_table() }
/^```/ {
  if (!code) {
    lang = trim(substr($0, 4))
    printf "%s  %s%s\n", accent, (lang == "" ? "code" : lang), reset
  }
  code = !code
  next
}
code { print "  " $0; next }
/^[$][$][[:space:]]*$/ { math = !math; next }
math { print "  " $0; next }
/^#+[[:space:]]/ {
  sub(/^#+[[:space:]]+/, "")
  printf "%s%s%s\n", heading, prose($0), reset
  next
}
/^[[:space:]]*\|/ {
  row = trim($0)
  if (row ~ /^[| :+-]+$/) next
  sub(/^\|/, "", row)
  sub(/\|$/, "", row)
  ncols = split(row, cells, /\|/)
  if (ncols > cols) cols = ncols
  rows++
  for (col = 1; col <= ncols; col++) {
    cell = prose(trim(cells[col]))
    table[rows, col] = cell
    if (length(cell) > size[col]) size[col] = length(cell)
    if (size[col] == 0) size[col] = 1
  }
  next
}
/^[[:space:]]*([-*+]|[0-9]+\.)[[:space:]]/ { wrap(prose($0), 2); next }
/^>[[:space:]]?/ { sub(/^>[[:space:]]?/, ""); wrap(prose($0), 2); next }
/^---+$/ { print ""; next }
NF { wrap(prose($0), 0); next }
{ print "" }
END { if (rows) print_table() }

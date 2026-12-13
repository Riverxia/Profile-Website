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
function wrap(s, indent,    words, n, i, line, prefix) {
  prefix = sprintf("%*s", indent, "")
  n = split(trim(s), words, /[[:space:]]+/)
  line = prefix
  for (i = 1; i <= n; i++) {
    if (length(line) > indent && length(line) + length(words[i]) + 1 > width) {
      print line
      line = prefix
    }
    line = line (length(line) > indent ? " " : "") words[i]
  }
  print line
}
BEGIN { heading = "\033[1;93m"; accent = "\033[96m"; reset = "\033[0m" }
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
  printf "%s%s%s\n", accent, prose(trim(cells[1])), reset
  for (col = 2; col <= ncols; col++) wrap(prose(cells[col]), 2)
  next
}
/^[[:space:]]*([-*+]|[0-9]+\.)[[:space:]]/ { wrap(prose($0), 2); next }
/^>[[:space:]]?/ { sub(/^>[[:space:]]?/, ""); wrap(prose($0), 2); next }
/^---+$/ { print ""; next }
NF { wrap(prose($0), 0); next }
{ print "" }

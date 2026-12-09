
grep -c Alice chapter[0-1][0-9].txt > alice_lines.txt
wc -l chapter[0-1][0-9].txt > chapter_lines.txt
paste alice_lines.txt chapter_lines.txt

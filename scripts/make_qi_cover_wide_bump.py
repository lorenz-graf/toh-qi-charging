# Qi cover for the wide camera bump: the TOH DevKit's enclosed wide-bump cover (../toh-devkit/model/enclosed-wide-bump/)
# with make_qi_cover.py's coil, board and lead pockets. Writes model/wide-bump/qi-cover-wide-bump.stl (+ step/).
# Run from this folder: freecadcmd -c "exec(open('make_qi_cover_wide_bump.py').read())"
WIDE_BUMP = True
exec(open("make_qi_cover.py").read())

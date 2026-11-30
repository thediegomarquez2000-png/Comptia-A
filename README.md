# Rack & Stack A+

Duolingo-style CompTIA A+ (220-1201 / 220-1202) study app: guided lessons, glossary flashcards and word match, hands-on labs, full practice exams for Core 1 and Core 2, and an 8-week plan.

Static site (index.html + content.dat, gzipped lesson data). Progress syncs through Supabase using a private sync code (table public.aplus_progress, accessed only through the aplus_get_progress / aplus_save_progress functions).

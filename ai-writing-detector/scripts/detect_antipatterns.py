#!/usr/bin/env python3
"""
AI Slop Anti-Pattern Detector
Checks text against 100% of the anti-patterns from anti-patterns.md

Usage:
    python3 detect_antipatterns.py <input_file>

Outputs:
    - Categorized report to stdout
    - Full JSON results to /home/claude/full_results.json
"""

import re
import sys
import json
from collections import defaultdict


# ── Load input text ──
if len(sys.argv) < 2:
    print("Usage: python3 detect_antipatterns.py <input_file>")
    sys.exit(1)

with open(sys.argv[1], "r") as f:
    BLOG_TEXT = f.read()

text_lower = BLOG_TEXT.lower()
lines = BLOG_TEXT.split('\n')

results = defaultdict(list)


# ── Helpers ──

def find_occurrences(pattern, case_sensitive=False):
    flags = 0 if case_sensitive else re.IGNORECASE
    matches = []
    for i, line in enumerate(lines, 1):
        for m in re.finditer(pattern, line, flags):
            start = max(0, m.start() - 30)
            end = min(len(line), m.end() + 30)
            context = line[start:end].strip()
            matches.append({"line": i, "match": m.group(), "context": f"...{context}..."})
    return matches

def check_word_pattern(category, label, words):
    for word in words:
        if ' ' in word:
            pattern = re.escape(word)
        else:
            pattern = r'\b' + re.escape(word) + r'\b'
        matches = find_occurrences(pattern)
        results[category].append({
            "pattern": word,
            "label": label,
            "found": len(matches) > 0,
            "count": len(matches),
            "matches": matches
        })

def check_regex_pattern(category, label, pattern_str, description=""):
    matches = find_occurrences(pattern_str)
    results[category].append({
        "pattern": description or pattern_str,
        "label": label,
        "found": len(matches) > 0,
        "count": len(matches),
        "matches": matches
    })


# ══════════════════════════════════════════════════════════════════════
# 1. BANNED WORDS
# ══════════════════════════════════════════════════════════════════════

# Verbs
banned_verbs = [
    "delve", "delving", "dive into", "deep dive", "navigate", "navigating",
    "embark", "embarking", "foster", "fostering", "harness", "harnessing",
    "leverage", "leveraging", "unlock", "unlocking", "unpack", "unpacking",
    "underscore", "underscores", "bolster", "spearhead", "streamline",
    "illuminate", "facilitate", "utilize", "endeavor", "transcend",
    "revolutionize", "unleash", "elevate", "unveil", "shed light"
]
check_word_pattern("Banned Words", "Banned Verb", banned_verbs)

# Adjectives
banned_adjectives = [
    "crucial", "critical", "vital", "pivotal", "paramount", "robust",
    "seamless", "seamlessly", "cutting-edge", "game-changing", "game-changer",
    "transformative", "innovative", "compelling", "nuanced", "intricate",
    "multifaceted", "meticulous", "invaluable", "profound", "vibrant",
    "dynamic", "essential", "significant", "daunting", "ever-evolving",
    "whimsical", "bustling"
]
check_word_pattern("Banned Words", "Banned Adjective", banned_adjectives)

# Nouns
banned_nouns = [
    "landscape", "realm", "tapestry", "journey", "beacon", "symphony",
    "kaleidoscope", "labyrinth", "enigma", "crucible", "treasure trove",
    "testament", "interplay", "intricacies", "complexities", "synergy"
]
check_word_pattern("Banned Words", "Banned Noun", banned_nouns)

# Adverbs & Transitions
banned_adverbs = [
    "moreover", "furthermore", "additionally", "notably", "arguably",
    "certainly", "indeed", "nonetheless", "subsequently", "ultimately",
    "firstly", "secondly", "thirdly", "crucially", "tirelessly"
]
check_word_pattern("Banned Words", "Banned Adverb/Transition", banned_adverbs)

# Filler Phrases
filler_phrases = [
    "it's important to note that", "it's worth mentioning",
    "it's worth noting that", "important to understand",
    "remember that", "fear not", "that being said"
]
check_word_pattern("Banned Words", "Filler Phrase", filler_phrases)


# ══════════════════════════════════════════════════════════════════════
# 2. BANNED PHRASES
# ══════════════════════════════════════════════════════════════════════

# Opening Cliches
opening_cliches = [
    "in the rapidly evolving world of", "in today's fast-paced world",
    "in today's digital age", "in an era where", "as we navigate",
    "have you ever wondered", "what if i told you",
    "are you struggling with", "picture this",
    "let's dive in", "let's explore", "let's unpack"
]
check_word_pattern("Banned Phrases", "Opening Cliche", opening_cliches)

# Empty Intensifiers
empty_intensifiers = [
    "cannot be overstated", "more important than ever",
    "has become increasingly important", "it goes without saying",
    "needless to say", "at its core", "at the end of the day",
    "when it comes to", "in the realm of", "the world of"
]
check_word_pattern("Banned Phrases", "Empty Intensifier", empty_intensifiers)

# Formulaic Constructions
check_regex_pattern("Banned Phrases", "Formulaic: X isn't just Y, it's Z",
    r"isn't just\b.{1,40}\bit's\b",
    "X isn't just Y; it's Z")
check_regex_pattern("Banned Phrases", "Formulaic: Not only X but also Y",
    r"\bnot only\b.{1,50}\bbut also\b",
    "Not only X, but also Y")
check_regex_pattern("Banned Phrases", "Formulaic: Whether X or Y",
    r"\bwhether\b.{1,40}\bor\b",
    "Whether X or Y")
check_regex_pattern("Banned Phrases", "Formulaic: On one hand / other hand",
    r"\bon one hand\b",
    "On one hand... on the other hand")
check_regex_pattern("Banned Phrases", "Formulaic: While X is true, Y is also",
    r"\bwhile\b.{1,40}\bis (also|true|important)\b",
    "While X is true, Y is also important")
check_regex_pattern("Banned Phrases", "Formulaic: From X to Y (range framing)",
    r"\bfrom\b.{1,30}\bto\b",
    "From X to Y (range framing) - check manually for formulaic use")
check_regex_pattern("Banned Phrases", "Formulaic: It's not about X, it's about Y",
    r"it's not about\b.{1,40}\bit's about\b",
    "It's not about X, it's about Y")

# Fake Authority
fake_authority = [
    "many experts agree", "studies show", "research suggests",
    "experts recommend", "according to recent findings",
    "it is widely accepted that"
]
check_word_pattern("Banned Phrases", "Fake Authority", fake_authority)

# Weak Conclusions
weak_conclusions = [
    "in conclusion", "to summarize", "in summary", "overall",
    "by following these tips", "the key takeaway is",
    "moving forward"
]
check_word_pattern("Banned Phrases", "Weak Conclusion", weak_conclusions)

# AI-Specific Tells
ai_tells = [
    "despite its", "this is where", "think of it like",
    "i hope this email finds you well",
    "i trust this finds you in good health",
    "we extend our sincere gratitude",
    "and honestly", "curious what others think",
    "here's what actually happened"
]
check_word_pattern("Banned Phrases", "AI-Specific Tell", ai_tells)

# Hedging Clusters
hedging = [
    "might potentially", "could possibly", "may perhaps",
    "to some extent", "generally speaking", "from a broader perspective"
]
check_word_pattern("Banned Phrases", "Hedging Cluster", hedging)


# ══════════════════════════════════════════════════════════════════════
# 3. STRUCTURAL PATTERNS
# ══════════════════════════════════════════════════════════════════════

# ── Punctuation & Formatting ──

# Em-dashes (Unicode only, not markdown HR rules)
emdash_matches = []
for i, line in enumerate(lines, 1):
    stripped = line.strip()
    # Check for Unicode em-dash
    for m in re.finditer(r'\u2014', line):
        start = max(0, m.start() - 30)
        end = min(len(line), m.end() + 30)
        context = line[start:end].strip()
        emdash_matches.append({"line": i, "match": m.group(), "context": f"...{context}..."})
    # Check for double-dash in content (not HR rules)
    if stripped != '---' and '--' in stripped:
        for m in re.finditer(r'--(?!-)', line):
            start = max(0, m.start() - 30)
            end = min(len(line), m.end() + 30)
            context = line[start:end].strip()
            emdash_matches.append({"line": i, "match": m.group(), "context": f"...{context}..."})

results["Structural: Punctuation"].append({
    "pattern": "Em-dashes (major AI tell)",
    "label": "Em-dash usage",
    "found": len(emdash_matches) > 0,
    "count": len(emdash_matches),
    "matches": emdash_matches
})

# Colon-heavy titles
check_regex_pattern("Structural: Punctuation", "Colon-heavy title",
    r'^#{1,6}\s+.+:.+$',
    "Colon-heavy titles (X: The Y You Need to Know)")

# Bullet points mid-essay (excluding markdown horizontal rules like * * *, ---, ___)
bullet_sections = 0
in_prose = False
for i, line in enumerate(lines):
    stripped = line.strip()
    is_hr = bool(re.match(r'^(\*\s*){3,}$|^(-\s*){3,}$|^(_{3,})$', stripped))
    if stripped and not stripped.startswith('#') and not stripped.startswith('-') and not stripped.startswith('*') and not stripped.startswith('\u26f3') and not stripped.startswith('---'):
        in_prose = True
    if in_prose and (stripped.startswith('- ') or stripped.startswith('* ')) and not is_hr:
        bullet_sections += 1
        in_prose = False
results["Structural: Punctuation"].append({
    "pattern": "Bullet points appearing mid-essay",
    "label": "Mid-essay bullets",
    "found": bullet_sections > 0,
    "count": bullet_sections,
    "matches": [{"line": "N/A", "match": f"{bullet_sections} bullet sections found in prose flow", "context": "Check manually"}]
})

# Oxford comma consistency
oxford_matches = find_occurrences(r'\w+,\s+\w+,\s+and\s+\w+')
no_oxford = find_occurrences(r'\w+,\s+\w+\s+and\s+\w+')
is_religious = len(oxford_matches) > 3 and len(no_oxford) == 0
results["Structural: Punctuation"].append({
    "pattern": "Oxford comma (religious use without variation)",
    "label": "Oxford comma",
    "found": is_religious,
    "count": len(oxford_matches),
    "matches": oxford_matches[:5] if is_religious else [{"line": "N/A", "match": f"{len(oxford_matches)} oxford, {len(no_oxford)} non-oxford", "context": "Variation detected" if len(no_oxford) > 0 else "Low count, not flagged"}]
})


# ── Paragraph Architecture ──

paragraphs = [p.strip() for p in BLOG_TEXT.split('\n\n') if p.strip() and not p.strip().startswith('#') and not p.strip().startswith('---')]
para_lengths = [len(p.split()) for p in paragraphs if len(p.split()) > 5]

if para_lengths:
    avg_len = sum(para_lengths) / len(para_lengths)
    std_dev = (sum((l - avg_len)**2 for l in para_lengths) / len(para_lengths)) ** 0.5
    cv = std_dev / avg_len if avg_len > 0 else 0
    results["Structural: Paragraph"].append({
        "pattern": "Uniform paragraph lengths",
        "label": "Para length uniformity",
        "found": cv < 0.25,
        "count": len(para_lengths),
        "matches": [{"line": "N/A", "match": f"Avg: {avg_len:.0f} words, StdDev: {std_dev:.0f}, CV: {cv:.2f}", "context": f"Lengths: {para_lengths[:15]}..."}]
    })

sentences = re.split(r'[.!?]+', BLOG_TEXT)
sent_lengths = [len(s.split()) for s in sentences if len(s.split()) > 3]
if sent_lengths:
    avg_sent = sum(sent_lengths) / len(sent_lengths)
    std_sent = (sum((l - avg_sent)**2 for l in sent_lengths) / len(sent_lengths)) ** 0.5
    cv_sent = std_sent / avg_sent if avg_sent > 0 else 0
    results["Structural: Paragraph"].append({
        "pattern": "Uniform sentence lengths (avg 27+ words)",
        "label": "Sentence length uniformity",
        "found": avg_sent >= 27 or cv_sent < 0.3,
        "count": len(sent_lengths),
        "matches": [{"line": "N/A", "match": f"Avg: {avg_sent:.1f} words, StdDev: {std_sent:.1f}, CV: {cv_sent:.2f}", "context": f"Sample: {sent_lengths[:20]}..."}]
    })

# Transition-heavy openings
transition_starters = ["however", "therefore", "moreover", "furthermore", "additionally",
                       "meanwhile", "consequently", "nevertheless", "nonetheless",
                       "in addition", "as a result", "on the other hand"]
transition_para_count = 0
for p in paragraphs:
    first_word = p.split()[0].lower().rstrip(',') if p.split() else ""
    first_two = ' '.join(p.split()[:2]).lower().rstrip(',') if len(p.split()) >= 2 else ""
    if first_word in transition_starters or first_two in transition_starters:
        transition_para_count += 1
results["Structural: Paragraph"].append({
    "pattern": "Every paragraph starting with transition word",
    "label": "Transition-heavy openings",
    "found": transition_para_count > len(paragraphs) * 0.3,
    "count": transition_para_count,
    "matches": [{"line": "N/A", "match": f"{transition_para_count}/{len(paragraphs)} paragraphs start with transitions", "context": ""}]
})

# Sentence fragments (presence is HUMAN, absence is AI)
fragments = 0
for s in sentences:
    words = s.strip().split()
    if 1 <= len(words) <= 4 and s.strip():
        fragments += 1
results["Structural: Paragraph"].append({
    "pattern": "No sentence fragments (absence signals AI)",
    "label": "Fragment absence",
    "found": fragments == 0,
    "count": fragments,
    "matches": [{"line": "N/A", "match": f"{fragments} short fragments found", "context": "Presence of fragments = more human"}]
})

# And/But sentence starters (presence is HUMAN)
and_but_starts = find_occurrences(r'(?:^|\.\s+)(And|But)\s')
results["Structural: Paragraph"].append({
    "pattern": "Never starting sentences with And/But (absence signals AI)",
    "label": "And/But starters",
    "found": len(and_but_starts) == 0,
    "count": len(and_but_starts),
    "matches": and_but_starts if and_but_starts else [{"line": "N/A", "match": "No And/But starters found", "context": "Absence may signal AI"}]
})

# Consecutive paragraph anaphora (3+ paragraphs opening with the same word)
paragraphs = [p.strip() for p in BLOG_TEXT.split('\n\n') if p.strip()]
para_first_words = []
for p in paragraphs:
    cleaned = re.sub(r'^[\s#*\->\d.()]+', '', p).strip()
    tokens = cleaned.split()
    first_word = tokens[0].lower().rstrip('.,:;!?"\'') if tokens else ""
    para_first_words.append(first_word)

anaphora_runs = []
idx = 0
while idx < len(para_first_words):
    run_end = idx
    while (run_end + 1 < len(para_first_words)
           and para_first_words[run_end + 1] == para_first_words[idx]
           and para_first_words[idx]):
        run_end += 1
    run_length = run_end - idx + 1
    if run_length >= 3 and para_first_words[idx]:
        anaphora_runs.append({
            "line": "N/A",
            "match": f"'{para_first_words[idx]}' opens {run_length} consecutive paragraphs",
            "context": f"Paragraphs {idx + 1}-{run_end + 1}"
        })
    idx = run_end + 1

results["Structural: Paragraph"].append({
    "pattern": "Consecutive paragraph anaphora (3+ paragraphs same opener)",
    "label": "Paragraph anaphora",
    "found": len(anaphora_runs) > 0,
    "count": len(anaphora_runs),
    "matches": anaphora_runs if anaphora_runs else [{"line": "N/A", "match": "No anaphora runs detected", "context": ""}]
})

# Repetitive thematic anchoring (same abstract noun opens 2+ consecutive paragraphs)
abstract_nouns = {"gap", "shift", "problem", "issue", "challenge", "tension",
                  "disconnect", "question", "risk", "threat", "opportunity"}
thematic_hits = []
for i in range(len(para_first_words) - 1):
    word = para_first_words[i]
    if word in abstract_nouns and word == para_first_words[i + 1]:
        thematic_hits.append({
            "line": "N/A",
            "match": f"'{word}' opens paragraphs {i + 1} and {i + 2}",
            "context": "Abstract-noun thematic anchor"
        })

results["Structural: Paragraph"].append({
    "pattern": "Repetitive thematic anchoring (same abstract noun across consecutive paragraphs)",
    "label": "Thematic anchor repetition",
    "found": len(thematic_hits) > 0,
    "count": len(thematic_hits),
    "matches": thematic_hits if thematic_hits else [{"line": "N/A", "match": "No repetitive thematic anchors detected", "context": ""}]
})


# ── Section Patterns ──

check_regex_pattern("Structural: Sections", "Challenges + vague optimism",
    r"challeng.{0,200}(promising|bright|hopeful|optimistic|exciting future)",
    "Challenges section ending with vague optimism")
check_regex_pattern("Structural: Sections", "Future Prospects speculation",
    r"future (prospects|outlook|directions)",
    "Future Prospects section with speculation")
check_regex_pattern("Structural: Sections", "Listicle format",
    r"(top \d+|^\d+ (ways|tips|tricks|reasons|steps))",
    "Listicle formats (Top 5 Tips, 7 Ways to...)")

first_content_line = ""
for line in lines:
    if line.strip() and not line.strip().startswith('#') and not line.strip().startswith('---'):
        first_content_line = line.strip()
        break
results["Structural: Sections"].append({
    "pattern": "Opening with rhetorical questions",
    "label": "Rhetorical question opening",
    "found": first_content_line.endswith('?'),
    "count": 1 if first_content_line.endswith('?') else 0,
    "matches": [{"line": 1, "match": first_content_line[:80], "context": ""}]
})

stacked_q = find_occurrences(r'\?[^.]*\?')
results["Structural: Sections"].append({
    "pattern": "Stacking rhetorical questions",
    "label": "Stacked questions",
    "found": len(stacked_q) > 0,
    "count": len(stacked_q),
    "matches": stacked_q
})


# ── Rule of Three ──

staccato = find_occurrences(r'(\b\w+[\w\s]{1,15}\.\s+\b\w+[\w\s]{1,15}\.\s+\b\w+[\w\s]{1,15}\.)')
results["Structural: Rule of Three"].append({
    "pattern": "Staccato sentence clustering",
    "label": "Staccato triples",
    "found": len(staccato) > 0,
    "count": len(staccato),
    "matches": staccato[:5]
})

triple_adj = find_occurrences(r'\b\w+,\s+\w+,\s+and\s+\w+\b')
results["Structural: Rule of Three"].append({
    "pattern": "Triple adjective/noun lists",
    "label": "Triple lists",
    "found": len(triple_adj) > 0,
    "count": len(triple_adj),
    "matches": triple_adj[:5]
})


# ── Signposting ──

check_regex_pattern("Structural: Signposting", "First/Second/Third/Finally",
    r'\b(first|second|third|finally)\b[.,]',
    "First... Second... Third... Finally...")
check_regex_pattern("Structural: Signposting", "Key takeaway label",
    r'key takeaway',
    "Key takeaway: before every insight")
check_regex_pattern("Structural: Signposting", "Let's break this down",
    r"let's break (this|it) down",
    "Let's break this down: before every list")


# ── Content Red Flags ──

check_regex_pattern("Structural: Content Red Flags", "Promise-delivery mismatch",
    r'\bno (fluff|bs|nonsense)\b',
    "Promise of 'no fluff' followed by padding")

names_found = find_occurrences(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b')
numbers_found = find_occurrences(r'\b\d+[%+]?\b')
results["Structural: Content Red Flags"].append({
    "pattern": "Avoids all specific names, numbers, dates",
    "label": "Specificity check",
    "found": len(names_found) < 5 and len(numbers_found) < 3,
    "count": len(names_found) + len(numbers_found),
    "matches": [{"line": "N/A", "match": f"{len(names_found)} proper nouns, {len(numbers_found)} numbers found", "context": "More specifics = more human"}]
})

generic_names = find_occurrences(r'\b(Emily|Sarah|John|Jane|Mike|David)\b')
results["Structural: Content Red Flags"].append({
    "pattern": "Defaults to generic names (Emily, Sarah, John)",
    "label": "Generic names",
    "found": len(generic_names) > 0,
    "count": len(generic_names),
    "matches": generic_names
})

personal = find_occurrences(r"\b(we |we'|our |I |I')\b")
results["Structural: Content Red Flags"].append({
    "pattern": "No personal anecdotes or I/we statements",
    "label": "Personal voice check",
    "found": len(personal) == 0,
    "count": len(personal),
    "matches": [{"line": "N/A", "match": f"{len(personal)} personal pronoun uses found", "context": "More we/I = more human"}]
})

check_regex_pattern("Structural: Content Red Flags", "Engagement theater",
    r'(what do you think\??|curious what others think|let us know|share your thoughts)',
    "Engagement theater")


# ── Tone ──

contractions = find_occurrences(r"\b(isn't|aren't|won't|can't|don't|doesn't|didn't|couldn't|wouldn't|shouldn't|we're|they're|it's|that's|there's|here's|he's|she's|we've|I've|you'll|we'll)\b")
results["Structural: Tone"].append({
    "pattern": "Overly formal, no contractions",
    "label": "Contraction usage",
    "found": len(contractions) == 0,
    "count": len(contractions),
    "matches": [{"line": "N/A", "match": f"{len(contractions)} contractions found", "context": "More contractions = more human/informal"}]
})

hedges = find_occurrences(r'\b(might|could potentially|may perhaps|perhaps|arguably)\b')
results["Structural: Tone"].append({
    "pattern": "Hedging everything",
    "label": "Excessive hedging",
    "found": len(hedges) > 10,
    "count": len(hedges),
    "matches": hedges[:5]
})

results["Structural: Tone"].append({
    "pattern": "Lack of specific examples or anecdotes",
    "label": "Example richness",
    "found": False,
    "count": 0,
    "matches": [{"line": "N/A", "match": "Manual review needed", "context": "Check for real examples with names and data"}]
})

results["Structural: Tone"].append({
    "pattern": "Interchangeable content (any author could have written this)",
    "label": "Author voice distinctiveness",
    "found": False,
    "count": 0,
    "matches": [{"line": "N/A", "match": "Manual review needed", "context": "Check for distinctive voice, opinions, humor"}]
})

results["Structural: Tone"].append({
    "pattern": "Safe, beige statements nobody could disagree with",
    "label": "Beige/safe statements",
    "found": False,
    "count": 0,
    "matches": [{"line": "N/A", "match": "Manual review needed", "context": "Check for strong opinions vs. safe platitudes"}]
})

results["Structural: Tone"].append({
    "pattern": "Excessive positivity without acknowledging tradeoffs",
    "label": "Positivity without tradeoffs",
    "found": False,
    "count": 0,
    "matches": [{"line": "N/A", "match": "Manual review needed", "context": "Does the text acknowledge difficulties?"}]
})


# ══════════════════════════════════════════════════════════════════════
# REPORT
# ══════════════════════════════════════════════════════════════════════

print("=" * 80)
print("AI SLOP ANTI-PATTERN DETECTION REPORT")
print("=" * 80)

total_checks = 0
total_flags = 0
flagged_items = []

for category in results:
    cat_flags = 0
    cat_checks = 0
    cat_flagged = []
    cat_clean = []

    for item in results[category]:
        cat_checks += 1
        total_checks += 1
        if item["found"]:
            cat_flags += 1
            total_flags += 1
            cat_flagged.append(item)
        else:
            cat_clean.append(item)

    status = "\U0001f534 FLAGGED" if cat_flags > 0 else "\u2705 CLEAN"
    print(f"\n{'_' * 70}")
    print(f"  {status}  {category}  ({cat_flags}/{cat_checks} patterns detected)")
    print(f"{'_' * 70}")

    if cat_flagged:
        for item in cat_flagged:
            print(f"\n  \U0001f534 FOUND: {item['pattern']}")
            print(f"     Label: {item['label']}")
            print(f"     Occurrences: {item['count']}")
            for m in item['matches'][:3]:
                ctx = str(m.get('context', ''))[:100]
                print(f"     Line {m['line']}: {ctx}")
            flagged_items.append(item)

    if cat_clean:
        clean_names = [item['pattern'] for item in cat_clean]
        for name in clean_names[:5]:
            print(f"  \u2705 Clean: {name}")
        if len(clean_names) > 5:
            print(f"  \u2705 ... and {len(clean_names) - 5} more clean patterns")


# ── Summary ──

print(f"\n\n{'=' * 80}")
print("SUMMARY")
print(f"{'=' * 80}")
print(f"\nTotal anti-patterns checked:  {total_checks}")
print(f"Total flags raised:           {total_flags}")
print(f"Clean patterns:               {total_checks - total_flags}")
print(f"Flag rate:                    {total_flags/total_checks*100:.1f}%")

print(f"\n{'_' * 40}")
print("ALL FLAGGED ITEMS:")
print(f"{'_' * 40}")
for i, item in enumerate(flagged_items, 1):
    severity = "\u26a0\ufe0f  MINOR" if item['count'] <= 2 else "\U0001f534 NOTABLE"
    print(f"\n{i}. [{severity}] {item['pattern']}")
    print(f"   Count: {item['count']}")
    for m in item['matches'][:2]:
        print(f"   Line {m['line']}: {str(m.get('match',''))[:80]}")


# ── Positive Signals ──

print(f"\n\n{'=' * 80}")
print("POSITIVE SIGNALS (Human-like qualities)")
print(f"{'=' * 80}")

if len(contractions) > 10:
    print(f"  \u2705 Heavy contraction usage ({len(contractions)} instances)")
if len(personal) > 10:
    print(f"  \u2705 Strong personal voice ({len(personal)} we/our/I uses)")
if len(names_found) > 20:
    print(f"  \u2705 Rich specificity ({len(names_found)} proper nouns, {len(numbers_found)} numbers)")
if fragments > 5:
    print(f"  \u2705 Uses sentence fragments ({fragments} found)")
if len(and_but_starts) > 0:
    print(f"  \u2705 Starts sentences with And/But ({len(and_but_starts)} times)")
if len(contractions) <= 10:
    print(f"  \u26a0\ufe0f  Low contraction count ({len(contractions)})")
if len(personal) <= 10 and len(personal) > 0:
    print(f"  \u26a0\ufe0f  Limited personal voice ({len(personal)} uses)")
if len(personal) == 0:
    print(f"  \U0001f534 No personal pronouns found")
if fragments == 0:
    print(f"  \U0001f534 No sentence fragments found (very AI-like)")


# ── Save JSON ──

output_path = "/home/claude/full_results.json"
with open(output_path, "w") as f:
    json.dump({cat: [{k: v for k, v in item.items()} for item in items]
               for cat, items in results.items()}, f, indent=2, default=str)
print(f"\n\nFull JSON results saved to {output_path}")

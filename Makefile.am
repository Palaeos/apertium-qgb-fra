###############################################################################
## Makefile for qgb--French
###############################################################################

LANG1=qgb
LANG2=fra
PREFIX1=$(LANG1)-$(LANG2)
PREFIX2=$(LANG2)-$(LANG1)

BASENAME=apertium-$(PREFIX1)

TARGETS_DIR1 =		\
	$(PREFIX1).prob		\
	$(PREFIX1).rlx.bin	\
	$(PREFIX1).autobil.bin	\
	$(PREFIX1).autolex.bin	\
	$(PREFIX1).autogen.bin	\
	$(PREFIX1).autopgen.bin	\
	$(PREFIX1).autoseq.bin	\
	$(PREFIX1).revautoseq.bin	\
	$(PREFIX1).rtx.bin

TRIMMED_TARGETS_DIR1 = \
	$(PREFIX1).automorf.bin

UNTRIMMED_TARGETS_DIR1 = \
	$(PREFIX1).automorf-untrimmed.bin

TARGETS_DIR2 =		\
	$(PREFIX2).prob		\
	$(PREFIX2).rlx.bin	\
	$(PREFIX2).autobil.bin	\
	$(PREFIX2).autolex.bin	\
	$(PREFIX2).autogen.bin	\
	$(PREFIX2).autopgen.bin	\
	$(PREFIX2).autoseq.bin	\
	$(PREFIX2).revautoseq.bin	\
	$(PREFIX2).rtx.bin	\
	$(PREFIX2).perf.rtx.bin

TRIMMED_TARGETS_DIR2 = \
	$(PREFIX2).automorf.bin

UNTRIMMED_TARGETS_DIR2 = \
	$(PREFIX2).automorf-untrimmed.bin

TARGETS_COMMON = $(TARGETS_DIR1) $(TRIMMED_TARGETS_DIR1) \
				 $(TARGETS_DIR2) $(TRIMMED_TARGETS_DIR2) qgb-story.py qgb-break.py qgb-case.py qgb-pregen.py qgb-neural.py qgb-kam.py

SOURCES = \
	$(BASENAME).$(PREFIX1).arx			\
	$(BASENAME).$(PREFIX2).arx			\
	$(BASENAME).$(PREFIX1).rtx	\
	$(BASENAME).$(PREFIX2).rtx	\
	$(BASENAME).$(PREFIX1).lsx	\
	$(BASENAME).$(PREFIX2).lsx	\
	$(BASENAME).$(PREFIX1).dix			\
	$(BASENAME).$(PREFIX1).lrx			\
	$(BASENAME).$(PREFIX2).lrx			\
	$(PREFIX2)-imparfait.py			\
	$(PREFIX2).imparfait.json

qgb-fra: $(TARGETS_DIR1) $(TRIMMED_TARGETS_DIR1)
fra-qgb: $(TARGETS_DIR2) $(TRIMMED_TARGETS_DIR2)
untrimmed: $(TARGETS_DIR1) $(UNTRIMMED_TARGETS_DIR1) $(TARGETS_DIR2) $(UNTRIMMED_TARGETS_DIR2)

# This include defines goals for install-modes, .deps/.d, autobil.prefixes and .mode files:
@ap_include@

if ENABLE_LINTER
TARGETS_COMMON += lint
endif

.PHONY: lint

lint:
	apertium-lint

###############################################################################
## Monolingual transducers
###############################################################################

# -------------------
# qgb analysis:
# -------------------

$(PREFIX1).automorf-untrimmed.bin: $(AP_SRC1)/$(LANG1).automorf.bin
	cp $< $@

$(PREFIX1).automorf.bin: $(PREFIX1).automorf-untrimmed.bin $(PREFIX1).autobil.bin
	lt-trim $^ $@

# -------------------
# qgb generation:
# ---------------------



$(PREFIX2).autogen.bin: $(AP_SRC1)/$(LANG1).autogen.bin
	cp $< $@

# -------------------
# French analysis:
# -------------------

$(PREFIX2).automorf-untrimmed.bin: $(AP_SRC2)/$(LANG2).automorf.bin
	cp $< $@

$(PREFIX2).automorf.bin: $(PREFIX2).automorf-untrimmed.bin $(PREFIX2).autobil.bin
	lt-trim $^ $@

# -------------------
# French generation:
# ---------------------



$(PREFIX1).autogen.bin: $(AP_SRC2)/$(LANG2).autogen.bin
	cp $< $@

###############################################################################
## Tagger models
###############################################################################

$(PREFIX1).prob: $(AP_SRC1)/$(LANG1).prob
	cp $< $@

$(PREFIX2).prob: $(AP_SRC2)/$(LANG2).prob
	cp $< $@

###############################################################################
## Disambiguation rules
###############################################################################


$(PREFIX1).rlx.bin: $(AP_SRC1)/$(LANG1).rlx.bin
	cp $< $@


# apertium-fra's rules plus this pair's own (apertium-qgb-fra.fra-qgb.rlx), as in apertium-qgb-spa
$(PREFIX2).rlx.bin: $(AP_SRC2)/apertium-$(LANG2).$(LANG2).rlx $(BASENAME).$(PREFIX2).rlx
	cat $^ > $(PREFIX2).combined.rlx
	cg-comp $(PREFIX2).combined.rlx $@

###############################################################################
## Bilingual dictionaries
###############################################################################

$(PREFIX1).autobil.bin: $(BASENAME).$(PREFIX1).dix
	apertium-validate-dictionary $<
	lt-comp lr $< $@

$(PREFIX2).autobil.bin: $(BASENAME).$(PREFIX1).dix
	apertium-validate-dictionary $<
	lt-comp rl $< $@

###############################################################################
## Lexical selection rules
###############################################################################

$(PREFIX1).autolex.bin: $(BASENAME).$(PREFIX1).lrx
	apertium-validate-lrx $<
	lrx-comp $< $@

$(PREFIX2).autolex.bin: $(BASENAME).$(PREFIX2).lrx
	apertium-validate-lrx $<
	lrx-comp $< $@

$(PREFIX1).autoseq.bin: $(BASENAME).$(PREFIX1).lsx
	lsx-comp lr $< $@

$(PREFIX2).autoseq.bin: $(BASENAME).$(PREFIX2).lsx
	lsx-comp lr $< $@

$(PREFIX1).revautoseq.bin: $(BASENAME).$(PREFIX2).lsx
	lsx-comp rl $< $@

$(PREFIX2).revautoseq.bin: $(BASENAME).$(PREFIX1).lsx
	lsx-comp rl $< $@

###############################################################################
## Structural transfer rules
###############################################################################


$(PREFIX1).rtx.bin: $(BASENAME).$(PREFIX1).rtx
	rtx-comp $< $@

# Passé composé switch: the same rules compiled twice, excluding one named rule each time.
#   $(PREFIX2).rtx.bin      → le      (mode $(PREFIX2))
#   $(PREFIX2).perf.rtx.bin → nun le  (mode $(PREFIX2)_perf)
$(PREFIX2).rtx.bin: $(BASENAME).$(PREFIX2).rtx
	rtx-comp -e pc_perf $< $@

$(PREFIX2).perf.rtx.bin: $(BASENAME).$(PREFIX2).rtx
	rtx-comp -e pc_past $< $@

###############################################################################
## Postgeneration dictionaries
###############################################################################

$(PREFIX1).autopgen.bin: $(AP_SRC2)/$(LANG2).autopgen.bin
	cp $< $@

$(PREFIX2).autopgen.bin: $(AP_SRC1)/$(LANG1).autopgen.bin
	cp $< $@

###############################################################################
## Distribution
###############################################################################

EXTRA_DIST=	$(SOURCES) modes.xml $(BASENAME).$(PREFIX2).rlx fra-qgb-sentcase.py fra-qgb-postformat.py fra-qgb-neural.py qgb-neural-fra.py fra-nlp-service.py

###############################################################################
## Installation
###############################################################################

apertium_qgb_fradir=$(prefix)/share/apertium/$(BASENAME)/

# Files which should be installed to $(prefix)/share/apertium/$(BASENAME)/:
apertium_qgb_fra_DATA= $(TARGETS_COMMON) $(SOURCES)


# All modes are created by the same goal, listing several will just give problems with make -j2
noinst_DATA=modes/$(PREFIX1).mode

install-data-local: install-modes
uninstall-local: uninstall-modes

###############################################################################
## Cleanup
###############################################################################

CLEANFILES = $(TARGETS_COMMON) $(UNTRIMMED_TARGETS_DIR1) $(UNTRIMMED_TARGETS_DIR2)
clean-local:
	-rm -rf .deps modes

###############################################################################
## Test
###############################################################################

test: all
	apertium-regtest test

# Story mode (AP_SETVAR=story): narrative past without le, shared by every X->qgb pair.
qgb-story.py: $(AP_SRC1)/qgb-story.py
	cp $< $@

# Parse boundaries around rtx-proc (qgb-break.py mark|unmark), shared by every pair.
qgb-break.py: $(AP_SRC1)/qgb-break.py
	cp $< $@

# Sentence case (qgb-case.py mark|capitalise), shared by every pair.
qgb-case.py: $(AP_SRC1)/qgb-case.py
	cp $< $@

# Before generation (qgb-pregen.py: -mo only before adjectives/adverbs, names as written), shared by every X->qgb pair.
qgb-pregen.py: $(AP_SRC1)/qgb-pregen.py
	cp $< $@

# Neural annotation (parse/coref via the per-language NLP service) and kam for yes/no
# questions, shared by every X->qgb pair.
qgb-neural.py: $(AP_SRC1)/qgb-neural.py
	cp $< $@
qgb-kam.py: $(AP_SRC1)/qgb-kam.py
	cp $< $@

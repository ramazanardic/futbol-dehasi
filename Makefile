# Tek hedef: günlük kupon hattı + sert kural kilidi. TARIH verilmezse betik bahis gününü kullanır.
# Örnek: make kupon QUANTFOOT_AI=geminitahmin TARIH=2026-11-29
PYTHON ?= python
TARIH  ?=
AI     ?= $(QUANTFOOT_AI)

.PHONY: kupon kuru
kupon:
	@if [ -n "$(AI)" ]; then export QUANTFOOT_AI="$(AI)"; fi; \
	$(PYTHON) scripts/gunluk_kupon.py $(if $(TARIH),--tarih $(TARIH),) $(if $(AI),--ai $(AI),)

kuru:
	@if [ -n "$(AI)" ]; then export QUANTFOOT_AI="$(AI)"; fi; \
	$(PYTHON) scripts/gunluk_kupon.py --kuru $(if $(TARIH),--tarih $(TARIH),) $(if $(AI),--ai $(AI),)

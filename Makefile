.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1802 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1802 demo
grafico:
	./bin/ara1802 grafico assets/grafico.svg
serve:
	./bin/ara1802 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1802 grafico /tmp/ara1802-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1802-grafico-check.svg
	./bin/ara1802 demo > /dev/null
	./bin/ara1802 route exemplo/metro.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

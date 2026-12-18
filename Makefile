.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1866 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1866 demo
grafico:
	./bin/ara1866 grafico assets/grafico.svg
serve:
	./bin/ara1866 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1866 grafico /tmp/ara1866-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1866-grafico-check.svg
	./bin/ara1866 demo > /dev/null
	./bin/ara1866 plan exemplo/dados.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

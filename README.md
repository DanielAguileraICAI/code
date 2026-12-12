# CODE: business strategy

Study page for the CODE course (Creación, Organización y Dirección de Empresas): the strategy tools taught diagram-first,
a one-page-per-unit summary for the exam, and a bank of exam-style business cases with model answers.

Live page: https://danielaguileraicai.github.io/code-estrategia/

- **Theory**: 12 units, from the exam map and the strategy process to industries and case templates. Each step has a
  purpose-made diagram, the key point, how to use it in a case answer and an exam trap.
- **Framework**: one zoomable mind map (about 1,400 nodes) that merges consulting-interview case frameworks with every
  course tool, plus an industries branch and a case-types branch. Tool nodes show their theory diagram and open the step.
- **Summary**: one card per theory step with its diagram and the rule to remember.
- **Practice**: the course's class cases (marked *Course material*) and new cases written in the same style (marked
  *New case*), each with points per question and a model answer.

## Build

`index.html` is generated; edit the sources in `build/` instead.

```sh
python3 build/check.py        # validate content and cases
python3 build/build.py        # write index.html
python3 build/test_page.py    # headless Chrome: JS errors, views, contents, anchors, practice flow
python3 build/preview.py u03  # render one unit's figures to build/previews/u03.png
./publish.sh                  # check, build, test, commit and push
```

Content lives in `build/content/uNN.py` (theory), `build/cases/*.py` (cases) and `build/framework/*.txt` (the map, as indented
outlines; `@step-id` attaches a theory diagram); `build/SPEC.md` describes the format.
The layout, CSS and page scripts come from the author's Deep Learning study page, so both pages look the same.

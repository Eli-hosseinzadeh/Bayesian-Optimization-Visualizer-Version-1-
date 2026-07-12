# Bayesian Optimization Visualizer

An interactive visualization that turns a Bayesian optimization search into generative art. Instead of only reporting a final answer, this project renders every step the optimizer takes — showing how it balances exploring the unknown against exploiting what it already knows works.

![status](https://img.shields.io/badge/status-active-success)
![python](https://img.shields.io/badge/python-3.9%2B-blue)
![license](https://img.shields.io/badge/license-MIT-lightgrey)

## Overview

Bayesian optimization is used across chemistry, materials science, and engineering to find the best setting for an expensive or time-consuming experiment, using as few trials as possible. This project makes that search process visible and explorable, rather than treating it as a black box.

The pipeline has two parts:

1. **Python backend** — runs a Gaussian-process-based Bayesian optimization (`scikit-optimize`) over an objective function, then exports every search step to a JSON file.
2. **Browser-based visualizer** (`p5.js`) — reads that JSON file and renders each step as a circle: position encodes where the optimizer searched, color encodes how good the result was, and size encodes search order.

## Demo

Open `visualize.html` in any modern browser, load a generated `bo_data.json` file, and watch the search trail appear.

*(Add a screenshot or short screen recording here once available.)*

## How it works

| Step | What happens |
|------|--------------|
| 1 | `bo_export.py` defines an objective function and runs `gp_minimize` from `scikit-optimize` for a fixed number of iterations |
| 2 | Each iteration's input (`x`), result (`y`), and step order are recorded |
| 3 | Results are serialized to `bo_data.json` |
| 4 | `visualize.html` loads the JSON client-side (no server required) and draws the search trail with `p5.js` |

## Getting started

### Requirements

- Python 3.9+
- A modern web browser (Chrome, Firefox, Edge)

### Installation

```bash
git clone https://github.com/Eli-hosseinzadeh/Bayesian-Optimization-Visualizer-Version-1-.git
cd Bayesian-Optimization-Visualizer-Version-1-
pip install -r requirements.txt
```

### Usage

1. Run the optimizer and export the results:
   ```bash
   python bo_export.py
   ```
   This creates `bo_data.json` in the same folder.

2. Open `visualize.html` in your browser.

3. Click **Choose File** and select `bo_data.json`.

4. The search trail renders automatically — green circles indicate better results, red indicates worse, and circle size grows with step order.

## Project structure

```
.
├── bo_export.py       # runs Bayesian optimization and exports results to JSON
├── bo_data.json        # generated search data (created after running bo_export.py)
├── visualize.html      # p5.js visualization, reads bo_data.json
├── requirements.txt    # Python dependencies
└── README.md
```

## Roadmap

- [ ] Replace the synthetic objective function with a real-world dataset (e.g. inflation data)
- [ ] Add an uncertainty overlay showing the model's confidence at each step
- [ ] Animate the search trail over time instead of showing all steps at once
- [ ] Support multiple simultaneous optimization runs for comparison

## Acknowledgments

Built using [scikit-optimize](https://scikit-optimize.github.io/) and [p5.js](https://p5js.org/).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

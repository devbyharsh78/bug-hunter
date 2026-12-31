# Bug Hunter

UI test automation framework for the practice site [saucedemo.com](https://www.saucedemo.com).

**Stack:** Python, Selenium WebDriver, PyTest, Page Object Model, pytest-html, GitHub Actions

## What it covers
- Valid and invalid login
- Product images, sorting, add to cart and checkout
- Same checks run for `standard_user` and the faulty `problem_user`
- Screenshot on failure and HTML report

## Run
    pip install -r requirements.txt
    pytest

Report: `reports/report.html`. Screenshots: `screenshots/`.
Tests for `problem_user` are marked XFAIL because they are expected to find bugs.

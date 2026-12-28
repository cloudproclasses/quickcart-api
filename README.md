# QuickCart API: a GitHub Actions demo

A small shopping-cart price API with a CI/CD pipeline.
The whole pipeline is in `.github/workflows/ci-cd.yml`.

    test (3.12, 3.13, 3.14)  ->  build  ->  deploy
              any failure  ->  alert

The deployment is simulated: the app starts on the GitHub runner and is
smoke-tested there. No cloud account or secrets are needed.

## What runs for each event

| Event | test | build | deploy |
|---|---|---|---|
| Pull request to main | yes | yes | skipped |
| Push to main | yes | yes | staging |
| Nightly schedule | yes | skipped | skipped |
| Run workflow button (from main) | yes | yes | staging or production |

## Setup

Create an empty GitHub repository, then run this in the project folder:

    git init -b main
    git add .
    git commit -m "Add QuickCart API and pipeline"
    git remote add origin https://github.com/YOUR-USERNAME/quickcart-api.git
    git push -u origin main

## Demo

1. **Push.** Open the Actions tab. Three test jobs run in parallel, then
   build, then deploy to staging. Alert is skipped.

2. **Pull request with a bug.** Create a branch:

       git switch -c bug-demo

   In `app.py`, change `price - (price` to `price + (price`. Then:

       git commit -am "Change discount calculation"
       git push -u origin bug-demo

   Open a pull request to main. Tests fail, build and deploy are skipped,
   and alert runs.

3. **Fix it.** Change `+` back to `-`, commit and push. The pull request
   turns green, but deploy is still skipped. Merge it, and staging deploys.

4. **Manual production release.** Actions > QuickCart CI/CD > Run workflow >
   branch `main`, environment `production`. The production warning step runs,
   and the smoke test shows `"environment":"production"`.

5. **Schedule.** Show the `cron` line. It cannot be triggered on demand, so
   temporarily change it to `*/5 * * * *` on main before class. Scheduled runs
   can start late. Change it back afterwards.

## Run it locally

    pip install -r requirements.txt
    python -m pytest -v
    python app.py

Then open http://localhost:5000/price/1000/discount/10

## Student exercises

1. Add `os: [ubuntu-latest, windows-latest]` to the matrix and use it in
   `runs-on`. How many test jobs run now?
2. Remove `needs: test` from build, then push a bug. What goes wrong?
3. Change `if: failure()` to `if: always()` on alert. When does it run now?

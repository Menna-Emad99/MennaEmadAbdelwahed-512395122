# Recruitment Analytics Dashboard

## Project overview
This project analyzes **180 synthetic candidate records** created for this coursework. The records are fictional and contain no real candidate names, phone numbers, or personal information.

The dataset includes application date, recruitment source, position, city, English level, interview outcomes, final status, and time to hire.

## Sample summary
- Applications: **180**
- Successful hires: **30**
- Overall hire rate: **16.7%**
- Largest application source: **Facebook**

These figures describe only the generated sample, not a real company.

## Files
- `recruitment_dataset.csv` — import into Power BI or Tableau.
- `analysis.py` — Python analysis and chart-generation code.
- `charts/` — sample charts.
- `requirements.txt` — Python libraries.
- `GITHUB_COMMANDS.md` — Git commands for the second task.

## Run in VS Code
1. Open this folder in VS Code.
2. Select Terminal > New Terminal.
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python analysis.py`
5. The summary appears in the terminal and charts are saved in `charts/`.

## Create the visuals in Power BI
1. Open Power BI Desktop.
2. Select **Get Data > Text/CSV** and import `recruitment_dataset.csv`.
3. Add these visuals:
   - Column chart: `Source` + count of `Candidate_ID`.
   - Bar chart: `Final_Status` + count of `Candidate_ID`.
   - Column chart: `Position` + count of `Candidate_ID`; filter `Final_Status` to `Hired`.
   - Line chart: `Application_Date` by Month + count of `Candidate_ID`.
   - Card visuals: total candidates, successful hires, and hire rate.
4. Create this measure for the hire rate (adjust table name if Power BI uses a different name):
   ```DAX
   Hire Rate =
   DIVIDE(
       CALCULATE(COUNTROWS('recruitment_dataset'), 'recruitment_dataset'[Final_Status] = "Hired"),
       COUNTROWS('recruitment_dataset')
   )
   ```
5. Format Hire Rate as Percentage.

## Questions the dashboard can answer
- Which source generated the most applications?
- At which recruitment stage were the most candidates rejected?
- Which position had the highest number of hires?
- How did applications and hires change month by month?

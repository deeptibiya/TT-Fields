
# Python for Biomedical Research

This directory contains Python practice exercises and data-processing implementations developed while learning Python for biomedical research.

## Current implementation

### Stage 1: Biological Dataset Processing

`stage1_dataset.py` demonstrates how Python can be used to:

- Organize biological sample identifiers.
- Associate samples with cell models and experimental conditions.
- Store numerical measurements.
- Apply basic quality-control flags.
- Iterate through and display sample information.

## Data status

All datasets currently used in these exercises are simulated and intended exclusively for programming practice.

They do not represent experimental findings or published TTFields research results.

## Learning roadmap

- [x] Basic biological dataset organization
- [ ] Quality-control checks
- [ ] Numerical calculations and summaries
- [ ] Structured data using dictionaries
- [ ] Reading and processing CSV files
- [ ] Exploratory data analysis
- [ ] Application to relevant published TTFields datasets

## Tools

- Python 3
- Visual Studio Code
- Git and GitHub
qc_pass = [True, True, True, False]

# Quality Control Summary

pass_count = 0
fail_count = 0

for qc_status in qc_pass:
    if qc_status:
        pass_count = pass_count + 1
    else:
        fail_count = fail_count + 1

total_samples = len(qc_pass)

pass_rate = (pass_count / total_samples) * 100

print("\nQUALITY CONTROL SUMMARY")
print("-----------------------")
print("Total samples:", total_samples)
print("Samples passed:", pass_count)
print("Samples requiring review:", fail_count)
print("QC pass rate:", pass_rate, "%")

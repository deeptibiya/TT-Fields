
# Stage 1: Biological Dataset Processing
# All values below are simulated for Python practice.

sample_ids = [
    "SIM_GBM_001",
    "SIM_GBM_002",
    "SIM_GBM_003",
    "SIM_GBM_004"
]

models = [
    "U87MG",
    "U87MG",
    "LN229",
    "LN229"
]

conditions = [
    "Control",
    "TTFields",
    "Control",
    "TTFields"
]

viability_percent = [92.4, 71.8, 89.1, 76.3]

qc_pass = [True, True, True, False]


# Display the information for each sample

print("SIMULATED GBM DATASET")
print("---------------------")

for i in range(len(sample_ids)):
    print("\nSample:", sample_ids[i])
    print("Cell model:", models[i])
    print("Condition:", conditions[i])
    print("Viability:", viability_percent[i], "%")

    if qc_pass[i]:
        print("QC status: PASS")
    else:
        print("QC status: REVIEW")

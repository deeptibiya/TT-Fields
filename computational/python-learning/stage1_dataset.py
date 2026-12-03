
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

qc_pass = [False, True, False, True]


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

# Identify samples requiring QC review

review_samples = []

for i in range(len(sample_ids)):
    if not qc_pass[i]:
        review_samples.append(sample_ids[i])

print("\nSAMPLES REQUIRING QC REVIEW")
print("---------------------------")

for sample in review_samples:
    print(sample)

print("Total samples requiring review:", len(review_samples))

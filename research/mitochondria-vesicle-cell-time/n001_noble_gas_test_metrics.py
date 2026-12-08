"""Test-only confusion-matrix helpers for synthetic N001 anomaly fixtures."""
def confusion_counts(rows):
    tp=fp=tn=fn=0
    for row in rows:
        truth=bool(row["expected_anomaly"])
        detected=bool(row["detected_anomaly"])
        if truth and detected: tp+=1
        elif truth and not detected: fn+=1
        elif not truth and detected: fp+=1
        else: tn+=1
    return {"TP":tp,"FP":fp,"TN":tn,"FN":fn,
            "false_positive_rate": fp/(fp+tn) if fp+tn else None,
            "false_negative_rate": fn/(fn+tp) if fn+tp else None}

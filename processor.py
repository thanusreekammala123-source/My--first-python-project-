# processor.py

def clean_text(text):
    return text.strip().title()


def build_summary(names):
    total = len(names)
    summary = {
        "total_names": total,
        "names": names
    }
    return summary
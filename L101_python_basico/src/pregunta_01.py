def pregunta_01():
    
    import gzip
    import re

    total = 0
    with gzip.open("data/data.csv.gz", "rt") as f:
        for line in f:
            parts = re.split(r"[\t,;\s]+", line.strip())
            if len(parts) < 2:
                continue
            try:
                total += int(parts[1])
            except ValueError:
                continue  

    return total
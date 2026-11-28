def merge_windows(windows):
    windowlst =sorted(windows)

    if not windowlst:
        return []

    result = [windowlst[0]]

    for start, end in windowlst[1:]:
        last_start, last_end = result[-1]
        if last_end >= start:
            result[-1] = (last_start, max(last_end, end))
        else:
            result.append((start,end))
    return result 

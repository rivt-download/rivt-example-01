from IPython.core.magic import register_line_magic

@register_line_magic
def whos_dict(line):
    expr = line.strip()
    try:
        d = eval(expr, get_ipython().user_ns)
    except Exception as e:
        print(f"Could not evaluate '{expr}': {e}")
        return

    if not isinstance(d, dict):
        print(f"'{expr}' is not a dictionary (got {type(d).__name__}).")
        return

    print(f"{'Key':<20} {'Type':<16} {'Data/Info'}")
    print("-" * 65)
    for k, v in sorted(d.items(), key=lambda item: str(item[0]).lower()):
        if str(k).startswith("__") and str(k).endswith("__"):
            continue
        t = type(v).__name__
        if isinstance(v, type):
            info = f"<class '{v.__module__}.{v.__name__}'>"
        elif hasattr(v, "shape"):
            info = f"shape={v.shape}"
        elif hasattr(v, "__len__") and not isinstance(v, (str, bytes)):
            try:
                info = f"len={len(v)}"
            except TypeError:
                info = repr(v)
        else:
            info = repr(v)

        info_str = str(info).replace("\n", " ")
        if len(info_str) > 40:
            info_str = info_str[:37] + "..."
        print(f"{str(k):<20} {t:<16} {info_str}")

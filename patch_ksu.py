import glob

for f in glob.glob("drivers/kernelsu/*.[ch]"):
    t = open(f).read()
    orig = t
    t = t.replace("#ifdef CONFIG_KPROBES", "#if 1")
    t = t.replace("#ifndef CONFIG_KPROBES", "#if 0")
    t = t.replace("defined(CONFIG_KPROBES)", "1")
    if t != orig:
        open(f, "w").write(t)
        print("Patched:", f)

f = "drivers/kernelsu/ksu.c"
t = open(f).read()
assert "#ifdef CONFIG_KPROBES" in t, "Not found"
t = t.replace("#ifdef CONFIG_KPROBES", "#if 1", 1)
open(f, "w").write(t)
print("Patched ksu.c OK")

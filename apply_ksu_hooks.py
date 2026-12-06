def patch_func(path, func_sig, before, after):
    txt = open(path).read()
    idx = txt.find(func_sig)
    assert idx != -1, f"Not found {func_sig} in {path}"
    brace = txt.find("{", idx)
    assert brace != -1, f"No brace for {func_sig} in {path}"
    new_txt = txt[:idx] + before + txt[idx:brace+1] + after + txt[brace+1:]
    open(path, "w").write(new_txt)
    print(f"Patched OK: {path}")

patch_func("fs/exec.c", "static int do_execveat_common(", "extern bool ksu_execveat_hook __read_mostly;\nextern int ksu_handle_execveat(int *fd, struct filename **filename_ptr, void *argv, void *envp, int *flags);\nextern int ksu_handle_execveat_sucompat(int *fd, struct filename **filename_ptr, void *argv, void *envp, int *flags);\n\n", "\n\tif (unlikely(ksu_execveat_hook))\n\t\tksu_handle_execveat(&fd, &filename, &argv, &envp, &flags);\n\telse\n\t\tksu_handle_execveat_sucompat(&fd, &filename, &argv, &envp, &flags);")
patch_func("fs/open.c", "long do_faccessat(", "extern int ksu_handle_faccessat(int *dfd, const char __user **filename_user, int *mode, int *flags);\n\n", "\n\tksu_handle_faccessat(&dfd, &filename, &mode, NULL);")
patch_func("fs/read_write.c", "ssize_t vfs_read(", "extern bool ksu_vfs_read_hook __read_mostly;\nextern int ksu_handle_vfs_read(struct file **file_ptr, char __user **buf_ptr, size_t *count_ptr, loff_t **pos);\n\n", "\n\tif (unlikely(ksu_vfs_read_hook))\n\t\tksu_handle_vfs_read(&file, &buf, &count, &pos);")
patch_func("fs/stat.c", "int vfs_statx(", "extern int ksu_handle_stat(int *dfd, const char __user **filename_user, int *flags);\n\n", "\n\tksu_handle_stat(&dfd, &filename, &flags);")
patch_func("drivers/input/input.c", "void input_event(", "extern bool ksu_input_hook __read_mostly;\nextern int ksu_handle_input_handle_event(unsigned int *type, unsigned int *code, int *value);\n\n", "\n\tif (unlikely(ksu_input_hook))\n\t\tksu_handle_input_handle_event(&type, &code, &value);")

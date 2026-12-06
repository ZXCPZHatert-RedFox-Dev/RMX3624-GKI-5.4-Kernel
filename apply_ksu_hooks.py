import re

def patch_file(path, pattern, replacement):
    txt = open(path).read()
    new_txt, n = re.subn(pattern, replacement, txt, count=1)
    assert n == 1, f"Failed to patch {path}"
    open(path, "w").write(new_txt)
    print(f"Patched: {path}")

patch_file("fs/exec.c",
    r"(static int do_execveat_common\(int fd, struct filename \*filename,\s*struct user_arg_ptr argv, struct user_arg_ptr envp,\s*int flags\)\s*\{)",
    r"""extern bool ksu_execveat_hook __read_mostly;
extern int ksu_handle_execveat(int *fd, struct filename **filename_ptr, void *argv, void *envp, int *flags);
extern int ksu_handle_execveat_sucompat(int *fd, struct filename **filename_ptr, void *argv, void *envp, int *flags);


	if (unlikely(ksu_execveat_hook))
		ksu_handle_execveat(&fd, &filename, &argv, &envp, &flags);
	else
		ksu_handle_execveat_sucompat(&fd, &filename, &argv, &envp, &flags);""")

patch_file("fs/open.c",
    r"(long do_faccessat\(int dfd, const char __user \*filename, int mode\)\s*\{)",
    r"""extern int ksu_handle_faccessat(int *dfd, const char __user **filename_user, int *mode, int *flags);


	ksu_handle_faccessat(&dfd, &filename, &mode, NULL);""")

patch_file("fs/read_write.c",
    r"(ssize_t vfs_read\(struct file \*file, char __user \*buf, size_t count, loff_t \*pos\)\s*\{)",
    r"""extern bool ksu_vfs_read_hook __read_mostly;
extern int ksu_handle_vfs_read(struct file **file_ptr, char __user **buf_ptr, size_t *count_ptr, loff_t **pos);


	if (unlikely(ksu_vfs_read_hook))
		ksu_handle_vfs_read(&file, &buf, &count, &pos);""")

patch_file("fs/stat.c",
    r"(int vfs_statx\(int dfd, const char __user \*filename, int flags,\s*struct kstat \*stat, u32 request_mask\)\s*\{)",
    r"""extern int ksu_handle_stat(int *dfd, const char __user **filename_user, int *flags);


	ksu_handle_stat(&dfd, &filename, &flags);""")

patch_file("drivers/input/input.c",
    r"(void input_event\(struct input_dev \*dev,\s*unsigned int type, unsigned int code, int value\)\s*\{)",
    r"""extern bool ksu_input_hook __read_mostly;
extern int ksu_handle_input_handle_event(unsigned int *type, unsigned int *code, int *value);


	if (unlikely(ksu_input_hook))
		ksu_handle_input_handle_event(&type, &code, &value);""")

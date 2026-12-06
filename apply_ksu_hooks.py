def patch_exact(path, target, before, after):
    txt = open(path).read()
    assert target in txt, f"Target not found in {path}"
    new_txt = txt.replace(target, before + target + after, 1)
    open(path, "w").write(new_txt)
    print(f"Patched OK: {path}")

patch_exact(
    "fs/exec.c",
    "static int do_execveat_common(int fd, struct filename *filename,
				  struct user_arg_ptr argv, struct user_arg_ptr envp,
				  int flags)
{",
    "extern bool ksu_execveat_hook __read_mostly;
extern int ksu_handle_execveat(int *fd, struct filename **filename_ptr, void *argv, void *envp, int *flags);
extern int ksu_handle_execveat_sucompat(int *fd, struct filename **filename_ptr, void *argv, void *envp, int *flags);

",
    "
	if (unlikely(ksu_execveat_hook))
		ksu_handle_execveat(&fd, &filename, &argv, &envp, &flags);
	else
		ksu_handle_execveat_sucompat(&fd, &filename, &argv, &envp, &flags);"
)

patch_exact(
    "fs/open.c",
    "long do_faccessat(int dfd, const char __user *filename, int mode)
{",
    "extern int ksu_handle_faccessat(int *dfd, const char __user **filename_user, int *mode, int *flags);

",
    "
	ksu_handle_faccessat(&dfd, &filename, &mode, NULL);"
)

patch_exact(
    "fs/read_write.c",
    "ssize_t vfs_read(struct file *file, char __user *buf, size_t count, loff_t *pos)
{",
    "extern bool ksu_vfs_read_hook __read_mostly;
extern int ksu_handle_vfs_read(struct file **file_ptr, char __user **buf_ptr, size_t *count_ptr, loff_t **pos);

",
    "
	if (unlikely(ksu_vfs_read_hook))
		ksu_handle_vfs_read(&file, &buf, &count, &pos);"
)

patch_exact(
    "fs/stat.c",
    "int vfs_statx(int dfd, const char __user *filename, int flags,
	      struct kstat *stat, u32 request_mask)
{",
    "extern int ksu_handle_stat(int *dfd, const char __user **filename_user, int *flags);

",
    "
	ksu_handle_stat(&dfd, &filename, &flags);"
)

patch_exact(
    "drivers/input/input.c",
    "void input_event(struct input_dev *dev,
		 unsigned int type, unsigned int code, int value)
{",
    "extern bool ksu_input_hook __read_mostly;
extern int ksu_handle_input_handle_event(unsigned int *type, unsigned int *code, int *value);

",
    "
	if (unlikely(ksu_input_hook))
		ksu_handle_input_handle_event(&type, &code, &value);"
)

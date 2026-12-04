from encore import config

app_name = "Encore"
def main():
    port, work_dir, lib_dirs = config.configValues()
    print(f"{app_name} starting on port {port}..., working in {work_dir}, libraries: {lib_dirs}")
if __name__ == "__main__":
    main()
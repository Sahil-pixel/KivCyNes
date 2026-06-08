from pythonforandroid.recipe import Recipe
import os
import subprocess
import shutil


class CynesRecipe(Recipe):

    version = "main"
    url = "https://github.com/Sahil-pixel/cynes/archive/refs/heads/main.zip"

    site_packages_name = "cynes"
    depends = ["python3", "numpy", "cmake", "pybind11"]
    hostpython_prerequisites = ["pybind11"]

    def build_arch(self, arch):

        build_dir = self.get_build_dir(arch)
        src_dir = self.get_build_dir(arch)
        os.makedirs(build_dir, exist_ok=True)

        toolchain = os.path.join(
            self.ctx.ndk_dir,
            "build/cmake/android.toolchain.cmake"
        )


        python_recipe = self.get_recipe("python3", self.ctx)

        python_include = os.path.join(
            python_recipe.get_build_dir(arch),
            "Include"
        )

        python_lib_dir = python_recipe.link_root(arch)

        python_lib = os.path.join(
            python_lib_dir,
            f"libpython{self.ctx.python_recipe.link_version}.so"
        )

        install_dir = self.ctx.get_python_install_dir(arch.arch)


        # pybind11 include from hostpython site-packages
        hostpython_recipe = self.get_recipe('hostpython3', self.ctx)
        hostpython_build = hostpython_recipe.get_build_dir(arch.arch)

        hostpython_site_packages = os.path.join(hostpython_build,"native-build","Lib","site-packages")

        pybind11_inc = os.path.join(hostpython_site_packages, "pybind11", "include")
        python_link_version = self.ctx.python_recipe.link_version
        python_lib_dir = python_recipe.link_root(arch.arch)
        python_library = os.path.join(python_lib_dir, f"libpython{python_link_version}.so")

        env = super().get_recipe_env(arch)
        env["PYTHON_INCLUDE_DIR"] = python_include
        env["PYTHON_LIBRARY"] = python_library
        env["PYTHON_EXECUTABLE"] = self.ctx.hostpython
        env["PYBIND11_INCLUDE_DIR"] = pybind11_inc


        # -------------------------
        # IMPORTANT: STOP HOST PYTHON LEAK
        # 
        # env.update({
        #     "PYTHONNOUSERSITE": "1",
        #     "PYTHONHOME": "",
        #     "PYTHONPATH": "",
        #     "PYBIND11_FINDPYTHON": "OFF",
        # })

        # -------------------------
        # CMAKE CONFIGURE
        # -------------------------
        subprocess.check_call([
            "cmake",
            "-S", src_dir,
            "-B", build_dir,

            f"-DCMAKE_TOOLCHAIN_FILE={toolchain}",
            f"-DANDROID_ABI={arch.arch}",
            f"-DANDROID_PLATFORM=android-{self.ctx.ndk_api}",

            "-DCMAKE_BUILD_TYPE=Release",

            #CRITICAL: FORCE PYTHON
            f"-DPYTHON_INCLUDE_DIR={python_include}",
            f"-DPYTHON_LIBRARY={python_lib}",
            f"-DPYTHON_EXECUTABLE={self.ctx.hostpython}",

            "-DPYBIND11_FINDPYTHON=OFF",
        ], env=env)

        #
        # BUILD
        #
        subprocess.check_call([
            "cmake",
            "--build", build_dir,
            "--", "-j4"
        ], env=env)

        
        # INSTALL
       # find correct extension
        pkg_dir = os.path.join(install_dir, "cynes")
        os.makedirs(pkg_dir, exist_ok=True)

        so_file = None
        for root, _, files in os.walk(build_dir):
            for f in files:
                if f.startswith("emulator") and f.endswith(".so"):
                    so_file = os.path.join(root, f)
                    break

        if not so_file:
            raise RuntimeError("emulator .so not found")

        # IMPORTANT: rename cleanly
        shutil.copy(so_file, os.path.join(pkg_dir, "emulator.so"))

recipe = CynesRecipe()
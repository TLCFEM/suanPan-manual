# Compiling on Windows

This page describes native compilation on Windows.
For the general prerequisites and source code instructions, see [Compile the Application](../Compile.md).

## Visual Studio

Modern Visual Studio (2019 and later) can directly open CMake projects without generating solution files.
Simply select **File > Open > Folder** and choose the suanPan source directory.
Visual Studio will detect `CMakeLists.txt` and configure the project automatically.

Alternatively, generate a solution file using CMake:

```bash
cmake -G "Visual Studio 17 2022" -A x64 -B build .
```

Then open `build/suanPan.sln` in Visual Studio.

## Visual Studio Code

Open the source code folder with VS Code.
Whether you choose GCC or MSVC, the configuration is done by CMake automatically.

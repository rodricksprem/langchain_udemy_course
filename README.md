to fix the error "

hint: `llvmlite` (v0.50.0) was included because `langchain-course` (v0.1.0) depends on `unstructured` (v0.27.39) which depends on `numba` (v0.68.1) which depends on `llvmlite`"

fix: need to run the below command in virtual environment
Pin unstructured, numba, and llvmlite together in a single uv add command so uv stops trying to resolve unstructured==0.27.39 (which forces numba==0.68.1 -> llvmlite==0.50.0, which has no x86_64 macOS wheels).

command:
uv add "llvmlite==0.44.0" "numba==0.61.2" "unstructured<0.20.0"

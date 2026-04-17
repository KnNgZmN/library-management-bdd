import subprocess
import sys


def run_command(command):
    """Ejecuta un comando en consola y retorna el código de salida"""
    print(f"\n▶ Ejecutando: {' '.join(command)}\n")
    result = subprocess.run(command)
    return result.returncode


def run_smoke():
    return run_command([
        sys.executable, "-m", "pytest",
        "-m", "smoke",
        "-v"
    ])


def run_regression():
    return run_command([
        sys.executable, "-m", "pytest",
        "-m", "regression",
        "-v"
    ])


def run_acceptance():
    return run_command([
        sys.executable, "-m", "pytest",
        "-m", "acceptance",
        "-v"
    ])


def main():
    print("\n================ PIPELINE DE PRUEBAS ================\n")

    # 1. SMOKE TESTS (primero siempre)
    if run_smoke() != 0:
        print("\n❌ Smoke Tests fallaron. Deteniendo pipeline.")
        sys.exit(1)

    print("\n✅ Smoke Tests OK")

    # 2. REGRESSION TESTS
    if run_regression() != 0:
        print("\n❌ Regression Tests fallaron. Deteniendo pipeline.")
        sys.exit(1)

    print("\n✅ Regression Tests OK")

    # 3. ACCEPTANCE TESTS
    if run_acceptance() != 0:
        print("\n❌ Acceptance Tests fallaron.")
        sys.exit(1)

    print("\n✅ Todos los tests pasaron correctamente!")


if __name__ == "__main__":
    main()
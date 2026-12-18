import pandas as pd

from experiments.experiment_A import run_experiment_A
from experiments.experiment_B import run_experiment_B
from experiments.experiment_C import run_experiment_C

from visualization.plots import generate_all_plots

def main():

    all_results = []

    print("\n========== RUNNING EXPERIMENT A ==========\n")
    results_A = run_experiment_A()
    all_results.extend(results_A)

    print("\n========== RUNNING EXPERIMENT B ==========\n")
    results_B = run_experiment_B()
    all_results.extend(results_B)

    print("\n========== RUNNING EXPERIMENT C ==========\n")
    results_C = run_experiment_C()
    all_results.extend(results_C)

    if not all_results:
        print("\nNo results collected.")
        return

    # Crear DataFrame
    df = pd.DataFrame(all_results)

    # Mostrar resumen
    print("\n========== RESULTS ==========\n")
    print(df)

    # Exportar CSV
    output_path = "results/benchmark_results.csv"
    output_path_A = "results/experiment_A_results.csv"
    output_path_B = "results/experiment_B_results.csv"
    output_path_C = "results/experiment_C_results.csv"

    df.to_csv(output_path, index=False)
    df[df["experiment"] == "A"].to_csv(output_path_A, index=False)
    df[df["experiment"] == "B"].to_csv(output_path_B, index=False)
    df[df["experiment"] == "C"].to_csv(output_path_C, index=False)

    print(f"\nResults exported to: {output_path}")

    # Generar gráficos
    generate_all_plots(output_path)


if __name__ == "__main__":
    main()
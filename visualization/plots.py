import matplotlib.pyplot as plt
import pandas as pd


# Global plotting style
plt.rcParams.update({
    "font.size": 12
})


# =========================================================
# EXPERIMENT A
# =========================================================

def plot_experiment_A(df):

    df_A = (
        df[df["experiment"] == "A"]
        .sort_values("t")
    )

    # ---------------- TIME ----------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        df_A["t"],
        df_A["general_time"],
        marker="o",
        markersize=7,
        label="General Decoder"
    )

    plt.plot(
        df_A["t"],
        df_A["abelian_time"],
        marker="s",
        markersize=7,
        label="Abelian Decoder"
    )

    plt.xlabel("Error correction capability t")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Experiment A: Time vs t")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "results/experiment_A_time.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # ---------------- MEMORY ----------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        df_A["t"],
        df_A["general_memory_MB"],
        marker="o",
        markersize=7,
        label="General Decoder"
    )

    plt.plot(
        df_A["t"],
        df_A["abelian_memory_MB"],
        marker="s",
        markersize=7,
        label="Abelian Decoder"
    )

    plt.xlabel("Error correction capability t")
    plt.ylabel("Memory Usage (MB)")
    plt.title("Experiment A: Memory vs t")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "results/experiment_A_memory.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# =========================================================
# EXPERIMENT B
# =========================================================

def plot_experiment_B(df):

    df_B = (
        df[df["experiment"] == "B"]
        .sort_values("group_order")
    )

    # ---------------- TIME ----------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        df_B["group_order"],
        df_B["general_time"],
        marker="o",
        markersize=7,
        label="General Decoder"
    )

    plt.plot(
        df_B["group_order"],
        df_B["abelian_time"],
        marker="s",
        markersize=7,
        label="Abelian Decoder"
    )

    plt.xscale("log", base=2)
    plt.yscale("log")

    plt.xlabel("Group Order |G|")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Experiment B: Scalability with Group Size")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "results/experiment_B_time.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # ---------------- MEMORY ----------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        df_B["group_order"],
        df_B["general_memory_MB"],
        marker="o",
        markersize=7,
        label="General Decoder"
    )

    plt.plot(
        df_B["group_order"],
        df_B["abelian_memory_MB"],
        marker="s",
        markersize=7,
        label="Abelian Decoder"
    )

    plt.xscale("log", base=2)
    plt.yscale("log")

    plt.xlabel("Group Order |G|")
    plt.ylabel("Memory Usage (MB)")
    plt.title("Experiment B: Memory vs Group Size")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "results/experiment_B_memory.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# =========================================================
# EXPERIMENT C
# =========================================================

def plot_experiment_C(df):

    df_C = (
        df[df["experiment"] == "C"]
        .sort_values("extension_degree")
    )

    # ---------------- TIME ----------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        df_C["extension_degree"],
        df_C["general_time"],
        marker="o",
        markersize=7,
        label="General Decoder"
    )

    plt.plot(
        df_C["extension_degree"],
        df_C["abelian_time"],
        marker="s",
        markersize=7,
        label="Abelian Decoder"
    )

    plt.xlabel("Extension Degree m")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Experiment C: Time vs Extension Degree")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "results/experiment_C_time.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # ---------------- MEMORY ----------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        df_C["extension_degree"],
        df_C["general_memory_MB"],
        marker="o",
        markersize=7,
        label="General Decoder"
    )

    plt.plot(
        df_C["extension_degree"],
        df_C["abelian_memory_MB"],
        marker="s",
        markersize=7,
        label="Abelian Decoder"
    )

    plt.xlabel("Extension Degree m")
    plt.ylabel("Memory Usage (MB)")
    plt.title("Experiment C: Memory vs Extension Degree")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "results/experiment_C_memory.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# =========================================================
# GENERATE ALL PLOTS
# =========================================================

def generate_all_plots(csv_path):

    df = pd.read_csv(csv_path)

    plot_experiment_A(df)
    plot_experiment_B(df)
    plot_experiment_C(df)

    print("[OK] All plots generated successfully.")
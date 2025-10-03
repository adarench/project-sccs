import matplotlib.pyplot as plt

# Run run_scc_analysis.py to populate the runtimes
from _runtimes import runtimes


def main():
    # Define this
    def theoretical_big_o(v, e):
        return v + e

    # Fill in from result using compute_coefficient
    coeff = 3.293152714102987e-07  # <PLACEHOLDER> - paste value from compute_coefficient_baseline.py

    vv = [v for _, _, v, _, _ in runtimes]
    ee = [e for _, _, _, e, _ in runtimes]

    times = [t for _, _, _, _, t in runtimes]

    # Plot empirical values
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(vv, ee, times, marker='o')

    predicted_runtime = [
        coeff * theoretical_big_o(v, e)
        for d, s, v, e, t in runtimes
    ]

    # Plot theoretical fit
    ax.plot(
        vv,
        ee,
        predicted_runtime,
        c='k',
        ls=':',
        lw=2,
        alpha=0.5
    )

    # Update title, legend, and axis labels as needed
    ax.legend(['Observed', 'Theoretical O(V+E) - Baseline (DFS pre/post)'])
    ax.set_xlabel('|V|')
    ax.set_ylabel('|E|')
    ax.set_zlabel('Runtime')
    ax.set_title('Time for Baseline (DFS pre/post) on Graph')

    # You are welcome to play with the view angle as you'd like
    # elev=90 might be interesting
    ax.view_init(elev=10, azim=-60)

    fig.savefig('_analysis/empirical_baseline.svg')
    fig.savefig('/Users/adarench/Downloads/project-scc/empirical_vs_theoretical_baseline.png')
    print('Plot saved to empirical_vs_theoretical_baseline.png and _analysis/empirical_baseline.svg')


if __name__ == '__main__':
    main()

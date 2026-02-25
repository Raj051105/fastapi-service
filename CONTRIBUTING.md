# Contribution Guidelines

## Branching Strategy

We follow a structured branching strategy to support **DevLake** and **DORA** metrics simulation.

1.  **Main Branch (`main`)**: Production-ready code. Deployments from here go to the **Production** environment.
2.  **Staging Branch (`staging`)**: Pre-production testing. Deployments from here go to the **Staging** environment.
3.  **Feature Branches**: For all new features and bug fixes.
    *   Naming: `feature/name` or `fix/name`.

## Development Workflow

1.  **Create a Branch**: `git checkout -b feature/my-cool-feature` (usually from `staging` or `main`)
2.  **Commit Changes**: Commit often.
3.  **Push**: `git push origin feature/my-cool-feature`
4.  **Open a Pull Request**:
    *   Target `staging` first for integration testing.
    *   Target `main` for production release.
5.  **CI Checks**: Checks must pass (Lint, Test, Typecheck).
6.  **Merge**:
    *   Merging to `staging` -> Deploys to Staging.
    *   Merging to `main` -> Deploys to Production.

## Release Process

1.  **Automated Deployments**: CD pipelines run automatically on push to `staging` or `main`.
2.  **Manual Tagging**: Use the **Release - Semantic Tagging** workflow to create version tags.

## DORA Metrics Simulation

*   **Deployment Frequency**: Tracked via GitHub Deployments created by the CD workflow.
*   **Lead Time for Changes**: Calculated from commit time to PR merge to deployment.
*   **Change Failure Rate**: Failed deployments create GitHub Issues labeled `incident` (simulated).

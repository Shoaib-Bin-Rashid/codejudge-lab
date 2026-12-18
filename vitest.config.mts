import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    include: ["tasks/typescript/**/tests/*.test.ts"],
    globals: false,
    pool: "forks",
    maxConcurrency: 2,
  },
});

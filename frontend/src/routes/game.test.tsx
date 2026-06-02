import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it } from "vitest";

import { QueryProvider } from "../lib/query";
import { Game } from "./game";

describe("Game", () => {
  beforeEach(() => {
    localStorage.clear();
  });

  it("renders the daily game shell", () => {
    render(
      <QueryProvider>
        <Game />
      </QueryProvider>,
    );
    expect(screen.getByText("Tokenminning")).toBeInTheDocument();
    expect(screen.getByText("Daily prompt puzzle")).toBeInTheDocument();
  });
});

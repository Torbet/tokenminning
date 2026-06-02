import { Outlet, RouterProvider, createRootRoute, createRoute, createRouter } from "@tanstack/react-router";
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";

import { QueryProvider } from "./lib/query";
import { Game } from "./routes/game";
import "./style.css";

const root = createRootRoute({ component: Outlet });
const index = createRoute({ getParentRoute: () => root, path: "/", component: Game });
const router = createRouter({ routeTree: root.addChildren([index]) });

declare module "@tanstack/react-router" {
  interface Register {
    router: typeof router;
  }
}

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <QueryProvider>
      <RouterProvider router={router} />
    </QueryProvider>
  </StrictMode>,
);

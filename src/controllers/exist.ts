import { Elysia, t } from "elysia";

export const existController = new Elysia().get(
  "/exist",
  async () => {
    return {
      message: "шок",
      status: "ok"
    };
  },
  {
    response: {
      "200": t.Object({
        message: t.String(),
        status: t.String(),
      }),
    },
    detail: {
      summary: "Check if service exists",
    },
  }
);

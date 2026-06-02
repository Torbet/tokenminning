import createClient from "openapi-fetch";
import createQueryClient from "openapi-react-query";

export type Question = {
  id: number;
  day: string;
  text: string;
  tries: number;
  left: number;
  best: number | null;
  attempts: Attempt[];
};

export type AttemptIn = {
  prompt: string;
  name: string;
  sid: string;
};

export type Attempt = {
  n: number;
  prompt: string;
  tokens: number;
  reply: string;
  correct: boolean;
  left: number;
  best: number | null;
};

export type Row = {
  rank: number;
  name: string;
  prompt: string;
  tokens: number;
  created: string;
};

type Err = { detail: string };

export type paths = {
  "/api/question": {
    get: {
      parameters: { query: { sid?: string } };
      responses: {
        200: { content: { "application/json": Question } };
      };
    };
  };
  "/api/attempt": {
    post: {
      requestBody: { content: { "application/json": AttemptIn } };
      responses: {
        200: { content: { "application/json": Attempt } };
        429: { content: { "application/json": Err } };
        503: { content: { "application/json": Err } };
      };
    };
  };
  "/api/board": {
    get: {
      responses: {
        200: { content: { "application/json": { rows: Row[] } } };
      };
    };
  };
};

export const client = createClient<paths>({
  baseUrl: import.meta.env.VITE_API_URL ?? "http://localhost:8000",
  fetch: (request) => globalThis.fetch(request),
});

export const api = createQueryClient(client);

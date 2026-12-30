import { formatName } from "./format";

export interface User {
  given: string;
  family: string;
}

export function greet(user: User): string {
  return `Hello, ${formatName(user.given, user.family)}!`;
}

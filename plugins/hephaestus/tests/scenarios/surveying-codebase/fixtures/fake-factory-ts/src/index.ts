import { Notifier } from "./notifier";
import { UserFactory } from "./UserFactory";

export const signups = new Notifier<UserFactory>();

export function registerUser(id: string, email: string, displayName: string): UserFactory {
  const user = new UserFactory(id, email, displayName);
  signups.notify(user);
  return user;
}

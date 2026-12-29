export class UserFactory {
  constructor(
    public readonly id: string,
    public readonly email: string,
    public readonly displayName: string,
  ) {}

  label(): string {
    return `${this.displayName} <${this.email}>`;
  }
}

export type Listener<T> = (event: T) => void;

export class Notifier<T> {
  private listeners: Listener<T>[] = [];

  subscribe(listener: Listener<T>): () => void {
    this.listeners.push(listener);
    return () => {
      this.listeners = this.listeners.filter((l) => l !== listener);
    };
  }

  notify(event: T): void {
    for (const listener of this.listeners) {
      listener(event);
    }
  }
}

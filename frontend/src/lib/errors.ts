

type AxiosErrLike<T = unknown> = {
  isAxiosError?: boolean;
  response?: { data?: T };
};

export function isAxiosErr<T = unknown>(err: unknown): err is AxiosErrLike<T> {
  return !!err && typeof err === "object" && (err as any).isAxiosError === true;
}


export function axiosDetail(err: unknown): string | null {
  if (isAxiosErr<{ detail?: string }>(err)) {
    return err.response?.data?.detail ?? null;
  }
  return null;
}


export type TokenResponse = { access_token: string; token_type?: string };
export type RegisterResponse = { id: number; email: string; is_admin: boolean };
export type ErrorResponse = { detail?: string };

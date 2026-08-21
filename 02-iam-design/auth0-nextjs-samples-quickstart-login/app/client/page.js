"use client";

import { useUser } from "@auth0/nextjs-auth0";

export default function ClientAuth() {
  const { user, isLoading } = useUser();

  if (isLoading) {
    return <p>Loading as client component...</p>;
  }

  if (!user) {
    return (
      <>
        <a href="/auth/login?screen_hint=signup">Signup</a>
        <br />
       <a href="/auth/login?audience=https%3A%2F%2Fai-chat-api&scope=openid%20profile%20email%20read%3Aai-data">
  Login
</a>
<a href="/auth/login?screen_hint=signup&audience=https%3A%2F%2Fai-chat-api&scope=openid%20profile%20email%20read%3Aai-data">
  Signup
</a>
      </>
    );
  }

  return (
    <>
      <p>Logged in as {user.email}</p>

      <h1>User Profile</h1>

      <pre>{JSON.stringify(user, null, 2)}</pre>

      <a href="/auth/logout">Logout</a>
    </>
  );
}

import { NextResponse } from "next/server";

export async function GET(request) {
  return NextResponse.json(
    {
      error: "Forbidden",
      message: "You need write:admin permission to access this endpoint"
    },
    { status: 403 }
  );
}
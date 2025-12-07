import { init } from "better-auth";

export const auth = init({
  secret: process.env.BETTER_AUTH_SECRET || "your-secret-key-change-in-production",
  database: {
    provider: "postgresql",
    url: process.env.DATABASE_URL || "postgresql://textbook_user:textbook_password@localhost:5432/textbook_db",
  },
  socialProviders: {
    google: {
      clientId: process.env.GOOGLE_CLIENT_ID || "",
      clientSecret: process.env.GOOGLE_CLIENT_SECRET || "",
    },
    github: {
      clientId: process.env.GITHUB_CLIENT_ID || "",
      clientSecret: process.env.GITHUB_CLIENT_SECRET || "",
    },
  },
  account: {
    accountModel: {
      createAccount: async (data) => {
        // Custom account creation logic
        console.log("Creating account:", data);
        return data;
      },
      updateAccount: async (accountId, data) => {
        // Custom account update logic
        console.log("Updating account:", accountId, data);
        return data;
      }
    }
  },
  user: {
    includeFields: ["skill_level", "hardware_profile", "language_preference"],
  },
  callbacks: {
    signIn: {
      async success(user, session, request) {
        // Handle successful sign in
        console.log("User signed in:", user.email);
        return { user, session };
      }
    }
  },
  emailAndPassword: {
    enabled: true,
    requireEmailVerification: false,
  },
  session: {
    expiresIn: 7 * 24 * 60 * 60, // 7 days
    updateAge: 24 * 60 * 60, // 24 hours
  }
});
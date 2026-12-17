/**
 * Guardian Rules — trigger patterns only.
 * Uses var to avoid re-declaration errors on SPA navigation re-injection.
 */
// Guard against re-declaration on SPA re-injection
if (typeof GUARDIAN_TRIGGERS === "undefined") {
  var GUARDIAN_TRIGGERS = [
    { id: "admin-access-policy",  watchFor: "AdministratorAccess" },
    { id: "public-s3-bucket",     watchFor: "Block all public access" },
    { id: "open-ssh-port",        watchFor: "0.0.0.0/0" },
    { id: "root-access-key",      watchFor: "Create access key" },
    { id: "delete-cloudtrail",    watchFor: "Delete trail" },
    { id: "delete-s3-bucket",     watchFor: "permanently delete" },
    { id: "disable-mfa",          watchFor: "Deactivate MFA" },
    { id: "public-lambda",        watchFor: "Allow all" },
    { id: "open-rdp-port",        watchFor: "3389" },
  ];
}

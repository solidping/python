# Changelog

## [0.20.0](https://github.com/solidping/python/compare/v0.19.0...v0.20.0) (2027-01-02)


### Features

* **api:** regenerate the SDK from SolidPing v0.82.0 (was v0.81.0) ([#59](https://github.com/solidping/python/issues/59)) ([c7b723e](https://github.com/solidping/python/commit/c7b723edb90a0fa0aabb709295f9c29fc3f3a2a9)):
  * **heartbeats:** expect a job at the times of a cron expression (`schedule`, with its `cron` and `timezone`), say how late it may be (`graceSeconds`) and how long it may run (`maxRunSeconds`), and read what the check received and what it waits for (`heartbeat`). `previewSchedule` gives the next times of an expression before it is saved
  * **incidents:** open, update and close incidents from the alerts of Alertmanager, Grafana or another tool (`receiveAlert`, with an integration of type `alerts`). Such an incident names its source (`alertSource`), and the incident list can keep only those of one source (`integrationUid`)
  * **on-call:** give a schedule its hours (`activeHours`) and the schedule that answers outside them (`offHoursScheduleUid`), and preview a schedule before it is saved (`previewOncallScheduleDraft`). Outside the hours nobody may be on call: `nextActiveAt` then says when somebody is again, and a preview slot can have no user
  * **status pages:** subscribe to chosen components of a page (`componentUids`), and change them later, for a webhook or Slack subscription (`updateStatusPageSubscriber`) or from the link in the emails of a subscriber (`getManagedStatusPageSubscription`, `updateManagedStatusPageSubscription`)
  * **reports:** a report schedule gives its number of recipients (`recipientCount`) to every member, while a viewer no longer gets their addresses

## [0.19.0](https://github.com/solidping/python/compare/v0.18.0...v0.19.0) (2027-01-01)


### Features

* **api:** regenerate the SDK from SolidPing v0.81.0 (was v0.80.0) ([#57](https://github.com/solidping/python/issues/57)) ([6ca59b1](https://github.com/solidping/python/commit/6ca59b1d15ec8b07a44aa8f5b9872b84551410e0)):
  * **single sign-on:** give an organization its own identity provider: prepare it as a draft, test it, then put it in use (`createIdentityProvider`, `saveIdentityProviderDraft`, `startIdentityProviderTest`, `activateIdentityProvider`), and see and settle the sign-ins it refused (`listIdentityProviderRefusals`, `resolveIdentityProviderRefusal`). The same operations exist for the provider of the whole server (`createIdentityProviderOfServer`...), except settling a refusal. An organization can also require single sign-on (`requiredSsoProviders` in `updateOrgSettings`): other sessions then get `SSO_REQUIRED`, and API tokens already issued keep working
  * **mail domains:** prove that an organization owns a mail domain, and see the accounts that use it (`addOrgDomain`, `checkOrgDomain`, `listOrgDomains`, `updateOrgDomain`, `listOrgDomainAccounts`)
  * **SCIM:** let an identity provider manage members and teams (`getScimConnection`, `createScimToken`, `revokeScimToken`, `deleteScimConnection`). A team managed this way has `managedByScim`, and can give its members a `role`
  * **sign-in:** prove a two-factor code on the current session (`stepUp2FA`), finish registering a passkey (`finishPasskeyRegistration`), and find where an address signs in (`lookupSsoProvider`). `confirm2FA` now returns an `accessToken` to use from then on, and `confirmRegistration` takes the `password` chosen at sign-up, which a v0.81.0 server asks for outside the browser that signed up
  * **checks and results:** a result says which private location agent ran it (`agent`), and `listOrgResults` can keep only the results of some agents (`agentUid`, along with `checkUid`). A check type says whether a script can judge its result (`supportsResultScript`)
  * **agents:** see since when two live processes share the identity of an agent (`identitySharedSince`)
  * **users:** Dutch (`nl`) joins the known locales

## [0.18.0](https://github.com/solidping/python/compare/v0.17.0...v0.18.0) (2026-12-29)


### Features

* **api:** support SolidPing v0.80.0 (was v0.79.1). Its API is the same, so the generated code does not change: the SDK is now tested against that version. On a v0.80.0 server, a JSONPath assertion of an HTTP or MQTT check can compare a number with the time of the check (`$nowMs - 2h`, or `$now` for Unix seconds), requested by [@matheusfenolio](https://github.com/matheusfenolio) ([#54](https://github.com/solidping/python/issues/54)) ([659c37b](https://github.com/solidping/python/commit/659c37b9adc8f6b88dff4c76f6abdca2759c4881))

## [0.17.0](https://github.com/solidping/python/compare/v0.16.0...v0.17.0) (2026-12-29)


### Features

* **api:** regenerate the SDK from SolidPing v0.79.1 (was v0.78.1) ([#52](https://github.com/solidping/python/issues/52)) ([935e555](https://github.com/solidping/python/commit/935e555d831a0461b1f8af704bc9cd4a428a0cf0)):
  * **checks:** the `reputation` check type joins the known ones, and a check can detect that it answers much slower than usual, with no threshold to choose (`slowAuto`, with the usual response times in `slowBaseline`). The server turns it on for new checks, unless `slowThresholdMs` is sent
  * **bulk changes:** add or remove integrations (`integrations`) and add a parent dependency (`dependsOn`) on several checks at once (`bulkUpdateChecks`)
  * **private locations:** run a check on one chosen agent (`agentUid`, also a filter of the check list), move the checks of an agent to another one (`moveAgentChecks`), and see the networks an agent may reach (`lanAccess`) and when and why it started (`startedAt`, `startReason`)
  * **incidents:** a check can alert without a listed incident (`quietIncidents`). These incidents are left out of the incident list unless it is called with `quiet=include` or `quiet=only`
  * **maintenance:** a one-time window can stay open, without `endAt`, until it is ended by hand (`endMaintenanceWindow`)

## [0.16.0](https://github.com/solidping/python/compare/v0.15.0...v0.16.0) (2026-12-26)


### Features

* **api:** regenerate the SDK from SolidPing v0.78.1 (was v0.78.0) ([#49](https://github.com/solidping/python/issues/49)) ([26d5963](https://github.com/solidping/python/commit/26d596324524a88d42c31727c96a7cab3a714d2f)):
  * **sign-up:** send the confirmation email of a pending sign-up again (`resendConfirmation`)
  * **sign-in:** two error codes join the known ones: `EMAIL_NOT_CONFIRMED`, when the sign-up still waits for its email confirmation, and `LOCAL_LOGIN_DISABLED`, when password login is switched off on the server

## [0.15.0](https://github.com/solidping/python/compare/v0.14.0...v0.15.0) (2026-12-24)


### Features

* **api:** regenerate the SDK from SolidPing v0.78.0 (was v0.77.0) ([#47](https://github.com/solidping/python/issues/47)) ([1f8f685](https://github.com/solidping/python/commit/1f8f68552c6897310db01f9dce0b27666ab248c1)):
  * **checks:** list the checks that failed lately, with their last failed runs and the related incident, whether or not one opened (`listRecentFailures`)
  * **Telegram:** find the chats a bot recently heard from, instead of looking up the chat ID by hand (`findTelegramChats`), and a refused `telegram-bot` channel test now says why in `code` (`TELEGRAM_CHAT_NOT_FOUND`, `TELEGRAM_BOT_BLOCKED`, `TELEGRAM_UNAUTHORIZED`...)
  * **users:** Ukrainian (`uk`) joins the known locales

## [0.14.0](https://github.com/solidping/python/compare/v0.13.0...v0.14.0) (2026-12-23)


### Features

* **api:** regenerate the SDK from SolidPing v0.77.0 (was v0.72.0) ([#42](https://github.com/solidping/python/issues/42), [#44](https://github.com/solidping/python/issues/44), [#45](https://github.com/solidping/python/issues/45), [#46](https://github.com/solidping/python/issues/46)) ([1edf011](https://github.com/solidping/python/commit/1edf011a550048d4519fe163332704b8a2203310), [63feaab](https://github.com/solidping/python/commit/63feaabfc6d6a77f06379fa3db4d17c5bec153bd), [fd2c6e2](https://github.com/solidping/python/commit/fd2c6e2c52af150bd8916bbe9b2c65ea1aab178a), [c1de489](https://github.com/solidping/python/commit/c1de489be71efc5ff6ab10686996d4b6f05aab39)):
  * **knowledge:** write contexts and notes for an organization, a group or a check (`createKnowledge`, `listKnowledge`, `getKnowledge`, `updateKnowledge`, `deleteKnowledge`), browse and restore their versions (`listKnowledgeVersions`, `revertKnowledge`), validate an agent's note (`validateKnowledge`), test a runbook trigger (`knowledgeTriggerMatches`), and read the effective context of a check or an incident (`getCheckContext`, `getIncidentContext`)
  * **agents:** list, update and revoke the agents of an organization (`listAgents`, `updateAgent`, `revokeAgent`), and manage the tokens of an AI agent integration (`createAgentToken`, `listAgentTokens`, `revokeAgentToken`)
  * **check discovery:** discovery now belongs to a check: run it on demand (`runCheckDiscovery`), list the checks that have it on (`listDiscoverySources`) and restore a dismissed suggestion (`restoreDiscoveredCheck`)
  * **sign-in:** passkey step-up (`beginPasskeyStepUp`, `finishPasskeyStepUp`) and confirmation of a mobile app sign-in (`getAppSignIn`, `confirmAppSignIn`, `cancelAppSignIn`)
  * **server administration:** signing keys (`listSigningKeys`, `rotateSigningKey`, `revokeSigningKey`), live workers (`listSystemWorkers`) and encryption status (`getEncryptionStatus`)
  * **users:** an account can have a `username`, and Japanese, Korean and Italian join the known locales
* **api:** the discovery scan operations are gone from the server, so they leave the SDK: `startDiscoveryScan`, `getDiscoveryScan`, `listDiscoveryScans`, `cancelDiscoveryScan`, `listDiscoveryTypes` and their models. Use the check discovery operations above instead ([#42](https://github.com/solidping/python/issues/42), [#45](https://github.com/solidping/python/issues/45)) ([1edf011](https://github.com/solidping/python/commit/1edf011a550048d4519fe163332704b8a2203310), [fd2c6e2](https://github.com/solidping/python/commit/fd2c6e2c52af150bd8916bbe9b2c65ea1aab178a))

## [0.13.0](https://github.com/fclairamb/solidping-python/compare/v0.12.0...v0.13.0) (2026-12-19)


### Features

* **api:** regenerate the SDK from SolidPing v0.72.0 (was v0.71.0): a check now reports when it was last disabled (`disabledAt`, omitted while it is enabled), and a failed raw result can carry a one-line cause of the failure (`failureReason`, requested with `with=failureReason` on the results endpoints) ([#39](https://github.com/fclairamb/solidping-python/issues/39)) ([941b31f](https://github.com/fclairamb/solidping-python/commit/941b31fa72c0c08ae307f60112cae44ad7ff4fef))

## [0.12.0](https://github.com/fclairamb/solidping-python/compare/v0.11.0...v0.12.0) (2026-12-18)


### Features

* **api:** regenerate the SDK from SolidPing v0.71.0 (was v0.70.0): check templates (save a check as a template with `saveCheckAsTemplate`, create one from it with `createCheckFromTemplate`, list and update its linked checks with `listTemplateLinkedChecks` and `propagateTemplate`, detach one with `detachTemplateLink`, set who can read it with `setTemplateVisibility`, download it as a file with `downloadTemplateDocument`, and read shared templates with `getSharedTemplate`, `listSharedTemplates` and `resolveTemplate`), propose the allowed hosts of a JS check script (`suggestJSAllowedHosts`), and hide a status page's recent updates timeline or past incidents section (`recentUpdates.hidden`, `pastIncidents.hidden`) ([#37](https://github.com/fclairamb/solidping-python/issues/37)) ([60a0608](https://github.com/fclairamb/solidping-python/commit/60a0608292f251a6741c08cb1e1b37b94271ef06))

## [0.11.0](https://github.com/fclairamb/solidping-python/compare/v0.10.0...v0.11.0) (2026-12-17)


### Features

* **api:** regenerate the SDK from SolidPing v0.70.0 (was v0.69.2): private regions for an organization (`listPrivateRegions`, `createPrivateRegion`, `updatePrivateRegion`, `deletePrivateRegion`), audit stream operations to test, retry and skip its backlog (`testAuditStream`, `retryAuditStream`, `skipAuditStream`, and the server-wide `listSystemAuditStreams`, `retrySystemAuditStream`), the Evidence API for audits (`getEvidenceIndex`, `getEvidenceInventory`, `getEvidenceIncidents`, `getEvidenceChanges`, `getEvidenceAvailability` with SLO attainment, `listEvidenceTokens`), member identity mappings per integration (`listIntegrationIdentities`, `syncIntegrationIdentities`, `setIntegrationIdentity`), resolving an AI agent's A2A Agent Card (`resolveA2AAgentCard`), the monitoring coverage report (`getMonitoringCoverage`) and the getting-started guide progress (`getOnboardingProgress`) ([#35](https://github.com/fclairamb/solidping-python/issues/35)) ([d6a0c61](https://github.com/fclairamb/solidping-python/commit/d6a0c611a77de571c67e0ccaec8c4fdbf0e07ad2))

## [0.10.0](https://github.com/fclairamb/solidping-python/compare/v0.9.0...v0.10.0) (2026-12-15)


### Features

* **api:** regenerate the SDK from SolidPing v0.69.2 (was v0.69.1): read and set an organization's default check regions (`getOrgDefaultRegions`, `setOrgDefaultRegions`, with the `inherited` regions from the system default), and read and set the system-wide region list and its default regions (`getSystemRegions`, `setSystemRegions`, `managedByEnv` when the server's environment pins them) ([#33](https://github.com/fclairamb/solidping-python/issues/33)) ([6d029a6](https://github.com/fclairamb/solidping-python/commit/6d029a652d897398d3712d339c51f42b9b110fb9))

## [0.9.0](https://github.com/fclairamb/solidping-python/compare/v0.8.0...v0.9.0) (2026-12-14)


### Features

* **api:** build and test the SDK against SolidPing v0.69.1 (was v0.69.0). The API is unchanged; the server now answers 400 `VALIDATION_ERROR` naming the field, instead of 500 `INTERNAL_ERROR`, when a check is created or updated with a malformed `period` or `regionSpread`, and a late agent result answers `CONFLICT` instead of `INTERNAL_ERROR` ([#31](https://github.com/fclairamb/solidping-python/issues/31)) ([8ff58a3](https://github.com/fclairamb/solidping-python/commit/8ff58a3199353f596da3f444b608629ac53165da))

## [0.8.0](https://github.com/fclairamb/solidping-python/compare/v0.7.0...v0.8.0) (2026-12-14)


### Features

* **api:** regenerate the SDK from SolidPing v0.69.0 (was v0.68.0): export the audit log as CSV or NDJSON (`exportEvents`), download a period's evidence pack (`getEvidencePack`), run and complete access reviews (`getAccessReview`, `completeAccessReview`), require two-factor authentication for an organization (`requireTwoFactor`, `membersWithoutTwoFactor`, `twoFactorEnrollmentRequired`), get the check dependency graph as a Mermaid flowchart (`format=mermaid`, optional `status` classes), read a status page's web app manifest (`statusPageManifest`) and set how often it refreshes (`refreshIntervalSeconds`), the new `mqtt-listen` check type (bulk delete reports `broker_in_use`, deleting an MQTT integration still in use returns 409), and the pt-BR and pt-PT locales ([#29](https://github.com/fclairamb/solidping-python/issues/29)) ([3d97958](https://github.com/fclairamb/solidping-python/commit/3d97958c9037106f9387ef80d6f37c16afee5866))

## [0.7.0](https://github.com/fclairamb/solidping-python/compare/v0.6.0...v0.7.0) (2026-12-12)


### Features

* **api:** regenerate the SDK from SolidPing v0.68.0 (was v0.67.1): delete your own account (`deleteMe`, GDPR erasure, the email retyped to confirm) and download your personal data as JSON (`exportMe`), and read the region verdicts of the last daily scheduling review without running one (`getLastSchedulingReview`, with an `adviceCode` per region) ([#27](https://github.com/fclairamb/solidping-python/issues/27)) ([335d63d](https://github.com/fclairamb/solidping-python/commit/335d63d579d13d6688014b67b75294ecd3e41d6b))

## [0.6.0](https://github.com/fclairamb/solidping-python/compare/v0.5.0...v0.6.0) (2026-12-10)


### Features

* **api:** regenerate the SDK from SolidPing v0.67.1 (was v0.66.0): planned maintenance can be left out of the availability (`availabilityExcludeMaintenance` in the organization settings, `excludeMaintenance` in the availability settings), and availability buckets report a `maintenance` status with `maintenanceChecks` and `maintenanceFailures` counts ([#25](https://github.com/fclairamb/solidping-python/issues/25)) ([d2ba7fd](https://github.com/fclairamb/solidping-python/commit/d2ba7fdb10cf84224c9f68ef81c30b4e35f71567))

## [0.5.0](https://github.com/fclairamb/solidping-python/compare/v0.4.0...v0.5.0) (2026-12-08)


### Features

* **api:** regenerate the SDK from SolidPing v0.66.0 (was v0.65.0): manage teams and their members, links and edit rights on check groups (`createTeam`, `listTeams`, `addTeamMember`, `setTeamLink`, `listCheckGroupTeams`…), nest check groups (`parentUid`), declare incidents that cover several checks or groups (`addIncidentTargets`, `removeIncidentTarget`), aggregate status page components by labels or picked checks (`selector`), preview a free check group slug (`suggestCheckGroupSlug`), and read the daily scheduling review (`getSchedulingReview`) ([#23](https://github.com/fclairamb/solidping-python/issues/23)) ([fa06b0d](https://github.com/fclairamb/solidping-python/commit/fa06b0d5e4272091f1cb112907516e6890ae7c10))

## [0.4.0](https://github.com/fclairamb/solidping-python/compare/v0.3.0...v0.4.0) (2026-12-06)


### Features

* **api:** regenerate the SDK from SolidPing v0.65.0 (was v0.64.0): read the state and exact payload of the anonymous usage ping (`getUsage`, super-admin only), hide a status page's visitor subscription widget (`settings.subscriptions.hidden`), and see when stored credentials are not encrypted (`credentialsEncryptionDisabled` on the current user, super admins only) ([#21](https://github.com/fclairamb/solidping-python/issues/21)) ([e8db976](https://github.com/fclairamb/solidping-python/commit/e8db976290f7b0ed78908357aab804094f120691))

## [0.3.0](https://github.com/fclairamb/solidping-python/compare/v0.2.0...v0.3.0) (2026-12-03)


### Features

* **api:** regenerate the SDK from SolidPing v0.64.0 (was v0.62.1): reset a check's history before a given date (`resetCheckHistory`, with a dry run), set a different impact on each component an incident affects, and give status page sections display settings (`settings.columns`, `settings.collapsedByDefault`) ([#19](https://github.com/fclairamb/solidping-python/issues/19)) ([dedea86](https://github.com/fclairamb/solidping-python/commit/dedea86b578152d3af363d5d08173fbcfa526ccc))

## [0.2.0](https://github.com/fclairamb/solidping-python/compare/v0.1.0...v0.2.0) (2026-12-03)


### Features

* **api:** regenerate the SDK from SolidPing v0.62.1 (was v0.59.0): declare incidents by hand and edit their postmortem (with an AI draft), add several checks to a status page section in one call, see a channel's last failed delivery, rotate an agent's sealing key and list sealing recipients, download agent releases, plus SOCKS5 proxies, maintenance windows tied to status pages and new incident fields (source, severity) ([#10](https://github.com/fclairamb/solidping-python/issues/10), [#13](https://github.com/fclairamb/solidping-python/issues/13), [#14](https://github.com/fclairamb/solidping-python/issues/14), [#17](https://github.com/fclairamb/solidping-python/issues/17)) ([8912d6d](https://github.com/fclairamb/solidping-python/commit/8912d6dfefd587b465e881c25fd369017e655e0c), [cc31411](https://github.com/fclairamb/solidping-python/commit/cc3141167edeb629b7ab0da9694f4db604700aaa), [ce2f5fa](https://github.com/fclairamb/solidping-python/commit/ce2f5fa7a52d6c65745223119106552be2758edb), [ce25a50](https://github.com/fclairamb/solidping-python/commit/ce25a50fd78a91cdda5be29e3de2e34efff2c044))

## 0.1.0 (2026-11-29)


### Features

* Python SDK generated from SolidPing's OpenAPI spec ([#5](https://github.com/fclairamb/solidping-python/issues/5)) ([3edf7c7](https://github.com/fclairamb/solidping-python/commit/3edf7c7584c83350ef5c4ac4dbda7466372fc552))

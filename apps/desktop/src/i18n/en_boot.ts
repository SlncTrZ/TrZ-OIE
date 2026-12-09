import type { Translations } from './types'

// The boot screen's copy (including the update-hold screen), composed by en.ts.
export const enBoot = {
  boot: {
    ready: 'TrZ-OIE Desktop is ready',
    desktopBootFailedWithMessage: message => `Desktop boot failed: ${message}`,
    steps: {
      connectingGateway: 'Connecting live desktop gateway',
      loadingSettings: 'Loading TrZ-OIE settings',
      loadingSessions: 'Loading recent sessions',
      retryingRemoteBackend: 'Reconnecting to the remote TrZ-OIE backend…',
      startingDesktopConnection: 'Starting desktop connection',
      startingTrZ-OIEDesktop: 'Starting TrZ-OIE Desktop…'
    },
    // The Webapp's boot copy: a browser tab does not name the Desktop app (lib/boot-copy).
    webapp: {
      ready: 'TrZ-OIE is ready',
      steps: {
        startingConnection: 'Starting connection',
        startingTrZ-OIE: 'Starting TrZ-OIE…'
      }
    },
    errors: {
      backgroundExited:
        'The service that runs your chats closed unexpectedly. Restart it to keep going — your chats and settings are safe.',
      backgroundExitedDuringStartup: 'TrZ-OIE stopped right after it started.',
      backendStopped: 'TrZ-OIE stopped working in the background',
      restartTrZ-OIE: 'Restart TrZ-OIE',
      openLogs: 'Open logs',
      desktopBootFailed: "TrZ-OIE couldn't start",
      gatewayConnectionLost: 'TrZ-OIE lost its connection',
      gatewayConnectionLostDetail:
        'Still trying to reconnect. You can keep reading and drafting. If this keeps up, reconnect now or check your connection settings.',
      reconnectNow: 'Reconnect now',
      connectionSettings: 'Connection settings',
      gatewaySignInRequired: 'Your remote TrZ-OIE signed you out',
      gatewaySignInRequiredDetail: 'Sign in again to reconnect. Your chats and settings are safe.',
      signInAgain: 'Sign in again',
      ipcBridgeUnavailable: "TrZ-OIE Desktop couldn't talk to its own background layer. Restart the app."
    },
    // Plain causes for a local backend boot failure (`classifyBootFailure`);
    // the raw output stays behind "Show recent logs".
    causes: {
      exitedEarly: "TrZ-OIE' background service stopped right after starting.",
      timedOut: "TrZ-OIE' background service didn't answer in time.",
      permission: "TrZ-OIE couldn't write to its data folder (permission problem).",
      diskFull: 'The disk is full, so TrZ-OIE could not start.',
      portInUse: 'Another program is using the network port TrZ-OIE needs.',
      installMissing: "Part of TrZ-OIE' installation is missing. Choose Repair install to put it back."
    },
    failure: {
      title: "TrZ-OIE couldn't start",
      description:
        "TrZ-OIE' background service didn't come up. Try one of the recovery steps below. Nothing here deletes your chats or settings.",
      details: 'Details',
      remoteTitle: 'Remote gateway sign-in required',
      remoteDescription:
        'Your remote gateway session has expired. Sign in again to reconnect. Nothing here deletes your chats or settings.',
      webappTitle: 'Sign in to TrZ-OIE',
      webappDescription: 'Run hermes webapp on this computer to sign this browser in.',
      retry: 'Retry',
      repairInstall: 'Repair install',
      useLocalGateway: 'Use local gateway',
      gatewaySettings: 'Gateway settings',
      back: 'Back',
      openLogs: 'Open logs',
      repairHint: 'Repair re-runs the installer and can take a few minutes on a fresh machine.',
      bundledReinstallHint:
        'This bundled install can’t repair itself from inside the app — reinstall the app to restore its backend.',
      reinstallApp: 'Reinstall the app',
      remoteSignInHint: signInLabel =>
        `Signs out of the saved remote browser session, then opens ${signInLabel}. Use local gateway to switch to the bundled backend instead.`,
      signOutAndSignIn: 'Sign out & sign in',
      remoteFailureHint: 'Check the gateway URL and sign-in under Gateway settings, or switch to the local gateway.',
      cloudDownTitle: 'Nous Cloud agent is down',
      cloudDownDescription:
        'The Nous-managed cloud agent this gateway connects to is returning a server error. It cannot be restarted from here — check its status, switch to the local gateway, or get support.',
      cloudDownHint:
        'The buttons below open the portal (instance status and controls) and our Discord for support.',
      cloudDownCheckPortal: 'Check Portal status',
      cloudDownDiscord: 'Get help on Discord',
      hideRecentLogs: 'Hide recent logs',
      showRecentLogs: 'Show recent logs',
      signedInTitle: 'Signed in',
      signedInMessage: 'Reconnecting to the remote gateway…',
      signInIncompleteTitle: 'Sign-in incomplete',
      signInIncompleteMessage: 'The login window closed before authentication finished.',
      browserSignInIncompleteMessage: 'Sign-in was not completed in the browser.',
      signInFailed: 'Sign-in failed',
      signInToRemoteGateway: 'Sign in to remote gateway',
      signInWithProvider: provider => `Sign in with ${provider}`,
      identityProvider: 'your identity provider'
    },
    updateHold: {
      title: 'An earlier update still holds TrZ-OIE',
      titleUnverified: "TrZ-OIE can't confirm the last update finished",
      description:
        "TrZ-OIE is holding off on starting so it can't load files an update may still be changing. It starts by itself as soon as the hold ends.",
      heldByProcess: pid =>
        `The update (process ${pid}) exited, but a process it started still holds the TrZ-OIE install.`,
      heldUnknown: 'An update exited, but a process it started still holds the TrZ-OIE install.',
      unverified: "The update helper couldn't check who owns the TrZ-OIE install right now. TrZ-OIE keeps checking.",
      since: time => `Waiting since ${time}`,
      lastChecked: time => `Last checked ${time}`,
      recoveryHint:
        'This usually clears in a few minutes. If it does not: quit TrZ-OIE, end leftover git or hermes processes (or restart the computer), then open TrZ-OIE again.',
      checkAgain: 'Check again',
      quit: 'Quit TrZ-OIE',
      openLogs: 'Open logs',
      startAnyway: 'Start anyway…',
      confirmTitle: 'Start TrZ-OIE while the update still holds it?',
      confirmBody:
        "The leftover update process may still be changing TrZ-OIE' files. Starting now can load a half-updated install, which may not work until you run the update again. TrZ-OIE records this choice in its log and leaves the update marker in place.",
      confirmKeepWaiting: 'Keep waiting',
      confirmStart: 'Start anyway',
      startAnywayRefused: 'What holds the install changed before TrZ-OIE could start. Review it and try again.'
    }
  }
} satisfies Pick<Translations, 'boot'>

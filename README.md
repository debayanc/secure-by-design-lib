# Security Guardrails for AWS CDK

This library provides custom AWS CDK Aspects to enforce security best practices and compliance guardrails within your infrastructure code.

## Purpose

The purpose of this project is to enable "Secure by Design" principles by detecting security misconfigurations—such as unencrypted resources or missing public access blocks—during the CDK synthesis phase. This helps prevent insecure infrastructure from being deployed.

## Features

The library currently includes the `S3SecurityCheck` aspect, which validates that:
- S3 Buckets have **Server-Side Encryption** enabled.
- S3 Buckets have **Public Access Block** configuration enabled.

## Usage

This library is consumed by the following sample CDK project to demonstrate these security controls:

- **Secure by Design POC**: https://github.com/debayanc/secure-by-design
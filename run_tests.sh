#!/bin/bash

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

if [[ -f "venv/bin/pytest" ]]; then
    PYTEST_BIN="./venv/bin/pytest"
elif [[ -f ".venv/bin/pytest" ]]; then
    PYTEST_BIN="./.venv/bin/pytest"
else
    PYTEST_BIN="pytest"
fi

PLATFORM=""
DEVICE_NAME=""
UDID=""
PLATFORM_VERSION=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --platform)
            PLATFORM="$2"
            shift 2
            ;;
        --device-name)
            DEVICE_NAME="$2"
            shift 2
            ;;
        --udid)
            UDID="$2"
            shift 2
            ;;
        --platform-version)
            PLATFORM_VERSION="$2"
            shift 2
            ;;
        *)
            print_error "Unknown option: $1"
            exit 1
            ;;
    esac
done

if [[ -z "$PLATFORM" ]]; then
    print_error "Platform required. Use: --platform android or --platform ios"
    exit 1
fi

mkdir -p reports/screenshots

print_status "Running $PLATFORM tests..."

if [[ "$PLATFORM" == "ios" ]]; then
    TEST_FILE="tests/test_ios_pom.py"
else
    TEST_FILE="tests/test_android_pom.py"
fi

CMD="$PYTEST_BIN $TEST_FILE --html=reports/report.html --self-contained-html --platform $PLATFORM"

if [[ -n "$DEVICE_NAME" ]]; then
    CMD="$CMD --device-name $DEVICE_NAME"
fi

if [[ -n "$UDID" ]]; then
    CMD="$CMD --udid $UDID"
fi

if [[ -n "$PLATFORM_VERSION" ]]; then
    CMD="$CMD --platform-version $PLATFORM_VERSION"
fi

eval $CMD

print_success "Tests completed! Report: reports/report.html"

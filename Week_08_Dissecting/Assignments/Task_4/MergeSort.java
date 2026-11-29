import java.util.Arrays;
import java.util.Objects;

public final class MergeSort {
    private MergeSort() {
    }

    public static void sort(int[] values) {
        Objects.requireNonNull(values, "values must not be null");
        if (values.length < 2) {
            return;
        }

        int[] buffer = new int[values.length];
        sort(values, buffer, 0, values.length - 1);
    }

    private static void sort(int[] values, int[] buffer, int left, int right) {
        if (left >= right) {
            return;
        }

        int middle = left + (right - left) / 2;
        sort(values, buffer, left, middle);
        sort(values, buffer, middle + 1, right);
        merge(values, buffer, left, middle, right);
    }

    private static void merge(int[] values, int[] buffer, int left, int middle, int right) {
        System.arraycopy(values, left, buffer, left, right - left + 1);

        int first = left;
        int second = middle + 1;
        int output = left;

        while (first <= middle && second <= right) {
            if (buffer[first] <= buffer[second]) {
                values[output++] = buffer[first++];
            } else {
                values[output++] = buffer[second++];
            }
        }

        while (first <= middle) {
            values[output++] = buffer[first++];
        }
        while (second <= right) {
            values[output++] = buffer[second++];
        }
    }

    public static void main(String[] args) {
        int[] values = {38, 27, 43, 3, 9, 82, 10};
        sort(values);
        System.out.println(Arrays.toString(values));
    }
}
